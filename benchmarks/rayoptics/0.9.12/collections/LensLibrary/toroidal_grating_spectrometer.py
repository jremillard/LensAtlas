"""LensLibrary/toroidal_grating_spectrometer: one concave toroidal grating. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import YToroid
from rayoptics.elem.surface import DecenterData
from rayoptics.environment import OpticalModel, WvlSpec
from rayoptics.oprops.doe import DiffractionGrating
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (450.0, 550.0, 650.0)
NA = 0.05

# Surface: (radius, thickness, "REFL" for a mirror), or a coordinate break
# ("CB", thickness, decenter x, decenter y, tilt x, tilt y, tilt z).
ROWS = [
    ("CB", 0.0, 0, 0, 0, 0, 0),
    (-400.0, 0.0, "REFL"),  # toroidal grating, stop; radius in YZ
    ("CB", -400.0, 0, 0, 0, 0, 0),
    ("CB", 20.8025012, 0, 90.21016049, 0, 0, 0),
    ("CB", 0.0, 0, 0, 12.70903299, 0, 0),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 400.0
for i, row in enumerate(ROWS, start=1):
    if row[0] == "CB":
        _, thickness, x, y, tx, ty, tz = row
        sm.add_surface([0.0, thickness])
        # The package's alpha and beta are left-handed.
        sm.ifcs[i].interact_mode = "phantom"
        sm.ifcs[i].decenter = DecenterData("decenter", x=x, y=y, alpha=-tx, beta=-ty, gamma=tz)
        sm.ifcs[i].decenter.update()
    else:
        sm.add_surface([row[0], row[1], *row[2:]])
for i, row in enumerate(ROWS, start=1):
    sm.gaps[i].thi = row[1]
sm.stop_surface = 2
sm.ifcs[2].profile = YToroid(r=-400.0, rR=-389.9765716)
sm.ifcs[2].phase_element = DiffractionGrating(grating_lpmm=400.0, order=1, interact_mode="reflect")
sm.update_model()  # the element model cannot represent these interfaces

# The object lies at the center of curvature. Rays that hit the grating at exactly normal incidence
# fail in the package by rounding (square root of -1e-16), so the point is moved by 1e-4 mm.
OBJECT_POINT = np.array([1e-4, 0.0, 0.0])
slope = math.tan(math.asin(NA))


def distance(px, py, wavelength):
    direction = np.array([px * slope, py * slope, 1.0])
    direction /= np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, OBJECT_POINT, direction, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(0.0, py, w)
    for w in WAVELENGTHS
    for py in (1.0, -1.0)  # top and bottom edge rays
)
print(json.dumps({"zemax_ih": float(largest)}))

"""LensLibrary/czt_spectCC: crossed Czerny-Turner spectrometer with a cylinder lens. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import YToroid
from rayoptics.elem.surface import Circular, DecenterData, Rectangular
from rayoptics.environment import OpticalModel, WvlSpec
from rayoptics.oprops.doe import DiffractionGrating
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (450.0, 550.0, 650.0)
NA = 0.05
BK7 = ("N-BK7", "Schott")

# Surface: (radius, thickness, material or "REFL"), or a coordinate break
# ("CB", thickness, decenter x, decenter y, tilt x, tilt y, tilt z). Radius 0 is flat.
ROWS = [
    (0.0, 181.161),
    ("CB", 0.0, 0, 60.0, 0, 0, 0),
    (-400.0, 0.0, "REFL"),  # collimator
    ("CB", -166.161, 0, -60.0, 0, 0, 0),
    ("CB", 0.0, 0, 50.20104353, -10.0, 0, 0),
    (0.0, 0.0, "REFL"),  # grating, stop
    ("CB", 166.161, 0, 0, 10.0, 0, 0),
    ("CB", 0.0, 0, 51.91315389, 0, 0, 0),
    ("CB", 0.0, 0, -60.0, 0, 0, 0),
    (-400.0, 0.0, "REFL"),  # re-imager
    ("CB", -147.6397896, 0, 58.61257294, 0, 0, 0),
    (0.0, -3.54, BK7),
    (0.0, 0.0),  # cylinder, set below
    (0.0, -83.7239501),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 0.0
medium = ()
for i, row in enumerate(ROWS, start=1):
    if row[0] == "CB":
        _, thickness, x, y, tx, ty, tz = row
        sm.add_surface([0.0, thickness, *medium])
        # The package's alpha and beta are left-handed.
        sm.ifcs[i].interact_mode = "phantom"
        sm.ifcs[i].decenter = DecenterData("decenter", x=x, y=y, alpha=-tx, beta=-ty, gamma=tz)
        sm.ifcs[i].decenter.update()
    elif row[2:] == ("REFL",):
        sm.add_surface([row[0], row[1], "REFL"])
    else:
        medium = row[2] if len(row) > 2 else ()
        sm.add_surface([row[0], row[1], *medium])
for i, row in enumerate(ROWS, start=1):
    sm.gaps[i].thi = row[1]
sm.stop_surface = 6
sm.ifcs[6].phase_element = DiffractionGrating(grating_lpmm=600.0, order=-1, interact_mode="reflect")
sm.ifcs[13].profile = YToroid(r=-206.72, rR=0.0)
for ifc in sm.ifcs:
    ifc.max_aperture = 1e10
sm.ifcs[3].clear_apertures = [Circular(radius=25.0, y_offset=-60.0)]
sm.ifcs[10].clear_apertures = [Circular(radius=25.0, y_offset=60.0)]
for i in (12, 13):
    sm.ifcs[i].clear_apertures = [Rectangular(x_half_width=25.0, y_half_width=20.0)]
sm.update_model()  # the element model cannot represent these interfaces

slope = math.tan(math.asin(NA))


def distance(px, py, wavelength):
    direction = np.array([px * slope, py * slope, 1.0])
    direction /= np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.zeros(3), direction, wavelength, check_apertures=True)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(r * math.cos(t), r * math.sin(t), w)
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({"zemax_ih": float(largest)}))

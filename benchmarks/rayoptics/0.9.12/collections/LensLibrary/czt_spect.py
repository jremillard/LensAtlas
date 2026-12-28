"""LensLibrary/czt_spect: Czerny-Turner spectrometer. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.surface import Circular, DecenterData
from rayoptics.environment import OpticalModel, WvlSpec
from rayoptics.oprops.doe import DiffractionGrating
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (450.0, 550.0, 650.0)
NA = 0.05

# Surface: (radius, thickness, "REFL" for a mirror), or a coordinate break
# ("CB", thickness, decenter y, tilt x). Radius 0 is flat.
ROWS = [
    (0.0, 181.361149),
    ("CB", 0.0, 60.0, 0.0),
    (-400.0, 0.0, "REFL"),  # collimator
    ("CB", -166.361149, -60.0, 0.0),
    ("CB", 0.0, 50.26320621, -10.0),
    (0.0, 0.0, "REFL"),  # grating, stop
    ("CB", 166.361149, 0.0, 10.0),
    ("CB", 0.0, 51.97568582, 0.0),
    ("CB", 0.0, -60.0, 0.0),
    (-400.0, 0.0, "REFL"),  # re-imager
    ("CB", -219.2420801, 58.61257294, 0.0),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 0.0
for i, row in enumerate(ROWS, start=1):
    if row[0] == "CB":
        _, thickness, y, tilt_x = row
        sm.add_surface([0.0, thickness])
        # The package's alpha is left-handed.
        sm.ifcs[i].interact_mode = "phantom"
        sm.ifcs[i].decenter = DecenterData("decenter", x=0.0, y=y, alpha=-tilt_x)
        sm.ifcs[i].decenter.update()
    else:
        sm.add_surface(list(row))
for i, row in enumerate(ROWS, start=1):
    sm.gaps[i].thi = row[1]
sm.stop_surface = 6
sm.ifcs[6].phase_element = DiffractionGrating(grating_lpmm=600.0, order=-1, interact_mode="reflect")
for ifc in sm.ifcs:
    ifc.max_aperture = 1e10
sm.ifcs[3].clear_apertures = [Circular(radius=25.0, y_offset=-60.0)]
sm.ifcs[10].clear_apertures = [Circular(radius=25.0, y_offset=60.0)]
sm.update_model()  # the element model cannot represent these interfaces

slope = math.tan(math.asin(NA))


def distance(py, wavelength):
    direction = np.array([0.0, py * slope, 1.0])
    direction /= np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.zeros(3), direction, wavelength, check_apertures=True)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(py, w)
    for w in WAVELENGTHS
    for py in (1.0, -1.0)  # top and bottom edge rays
)
print(json.dumps({"zemax_ih": float(largest)}))

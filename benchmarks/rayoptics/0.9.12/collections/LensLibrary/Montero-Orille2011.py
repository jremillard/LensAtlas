"""LensLibrary/Montero-Orille2011: Dyson-type spectrometer with a concave grating, f/1.5. RayOptics 0.9.12.

The package only has an approximate model of BK7, so the indices of lens.md are used.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.oprops.doe import DiffractionGrating
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (400.0, 700.0, 1000.0, 1350.0, 1700.0)
BK7 = InterpolatedMedium(
    "BK7", pairs=list(zip(WAVELENGTHS, (1.5308485, 1.513064, 1.5075022, 1.5031007, 1.4987249)))
)
FNO = 1.5
OBJECT = 62.298

ROWS = [  # radius, thickness, medium after
    (-62.298, 118.7, None),
    (-180.988, -118.7, "REFL"),  # grating, stop
    (-62.298, -62.28493462, BK7),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
osp["fov"] = FieldSpec(osp, key=["object", "height"], value=0.0, flds=[0.0])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for i, (radius, thickness, medium) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([medium] if medium else [])])
    if i == 2:
        sm.set_stop()
sm.ifcs[2].phase_element = DiffractionGrating(grating_lpmm=63.29, order=1, interact_mode="reflect")
sm.gaps[0].medium = BK7
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod

epd = abs(data.efl) / FNO
distance = OBJECT + data.enp_dist  # object to entrance pupil


def landing(px, py, wavelength):
    direction = np.array([px * epd / 2, py * epd / 2, distance])
    direction *= math.copysign(1.0, distance) / np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.array([0.0, 0.0, 0.0]), direction, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    landing(r * math.cos(t), r * math.sin(t), w)
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({"zemax_ih": float(largest)}))

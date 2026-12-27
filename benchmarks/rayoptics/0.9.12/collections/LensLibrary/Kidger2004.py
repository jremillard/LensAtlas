"""LensLibrary/Kidger2004: ten-element spherical lens, f = 4.5 mm. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
EPD = 6.0
ANGLES = (0.0, 1.4, 2.0)
STOP = 11
START = 10.0  # distance from the start of the rays to the first surface


def listed(name, *indices):
    """For FK51 and FK54 the package only has an approximate model, so the lens.md indices are used."""
    return (InterpolatedMedium(name, pairs=list(zip(WAVELENGTHS, indices))),)


FK51 = listed("FK51", 1.4905574, 1.4865611, 1.4847971)
FK54 = listed("FK54", 1.4403373, 1.437, 1.4355194)
LLF1, SF5, NKZFS4, NSK11 = (("LLF1", "Schott"), ("SF5", "Schott"), ("N-KZFS4", "Schott"), ("N-SK11", "Schott"))

ROWS = [  # radius (0 is flat), thickness, glass
    (0.0, 1.3, None),
    (17.35664, 2.60396, FK51),
    (-21.74533, 0.2, None),
    (5.97609, 2.63782, LLF1),
    (3.06343, 1.83096, None),
    (-3.01507, 3.90374, SF5),
    (18.74531, 2.93552, FK51),
    (-5.87789, 0.2, None),
    (59.18729, 0.7, NKZFS4),
    (8.38842, 2.52456, FK54),
    (-17.32874, 0.2, None),  # stop
    (12.83435, 1.95758, FK54),
    (-30.45877, 0.2, None),
    (10.76567, 1.95157, FK51),
    (-26.59881, 0.2, None),
    (4.31068, 2.15003, NSK11),
    (6.00286, 3.806186108, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=2.0, flds=list(ANGLES))
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == STOP:
        sm.set_stop()
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod
sm.gaps[0].thi = START  # the rays start on a plane this far in front
opm.update_model()


def landing(angle, px, py, wavelength):
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    shift = math.tan(a) * (data.enp_dist + START)
    start = np.array([px * EPD / 2, py * EPD / 2 - shift, 0.0])
    try:
        ray, _, _ = trace.trace(sm, start, direction, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    landing(angle, r * math.cos(t), r * math.sin(t), w)
    for angle in ANGLES
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 21)
    for t in np.linspace(0, 2 * math.pi, 73)
)
print(json.dumps({"zemax_f": float(abs(data.efl)), "zemax_bf": float(data.bfl), "zemax_ih": float(largest)}))

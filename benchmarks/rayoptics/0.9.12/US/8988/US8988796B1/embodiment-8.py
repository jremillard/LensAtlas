"""US8988796B1/embodiment-8: wide-angle lens, 4 elements, 1.68 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.68 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.787, 0.278, (1.544, 55.9)),  # 1
    (12.133, 0.022, None),
    (0.0, 0.145, None),  # 3: stop
    (-3.839, 0.668, (1.544, 55.9)),
    (-0.668, 0.194, None),  # 5
    (-0.273, 0.23, (1.639, 23.5)),
    (-0.569, 0.03, None),
    (0.784, 0.496, (1.53, 55.8)),
    (5.992, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),  # 10
    (0.0, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3232, 1.6281e-02, 1.5823e-01, 5.9941e-01, -1.3812e+01, 4.5317e+01, -4.446e+01, -4.7734e+01),
    2: (53.151, -1.2122e-02, -1.194e+00, 1.2093e+01, -2.0003e+01, -1.4998e+03, 1.2389e+04, -2.9058e+04),
    4: (51.693, -2.5602e-01, -1.0332e+00, 1.0464e+01, -1.994e+02, 1.213e+03, -4.4615e+03, 6.2425e+03),
    5: (-0.59308, -1.1508e-01, -6.8787e-01, -9.7964e-02, -6.2734e+00, 2.8529e+01, -4.4589e+01, 2.7908e+01),
    6: (-1.0578, 4.0391e+00, -2.6571e+01, 1.2417e+02, -3.9394e+02, 8.2748e+02, -9.7331e+02, 4.7213e+02),
    7: (-3.0032, 9.4553e-02, -4.417e+00, 1.9085e+01, -4.1568e+01, 5.5376e+01, -4.1902e+01, 1.3653e+01),
    8: (-0.86121, -6.6716e-01, 1.1395e+00, -1.7698e+00, 1.6239e+00, -8.6944e-01, 2.5418e-01, -3.1838e-02),
    9: (5.661, 7.7788e-01, -1.2944e+00, 1.0967e+00, -5.7605e-01, 1.8609e-01, -3.3617e-02, 2.5144e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

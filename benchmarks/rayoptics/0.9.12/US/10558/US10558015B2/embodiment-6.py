"""US10558015B2/embodiment-6: camera lens, 6 elements, 2.855 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.855 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.23844631, 6.273, (1.639, 44.87)),  # 1
    (8.221048079, 5.354, None),
    (-46.51362775, 1.739, (1.497, 81.61)),
    (5.322993263, 9.457, None),
    (57.21627912, 8.777, (1.639, 44.87)),  # 5
    (-11.28176743, -0.626, None),
    (0.0, 0.676, None),  # 7: stop
    (6.882336686, 7.43, (1.497, 81.61)),
    (-8.474933928, 0.064, None),
    (-8.331350283, 0.551, (2.003, 19.32)),  # 10
    (24.72557979, 1.212, None),
    (6.443730017, 7.3, (1.565, 58)),
    (-13.51157637, 0.8, None),
    (0.0, 0.5, (1.517, 64.13)),
    (0.0, 0.495, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.575855, 1.264085e-03, -6.536424e-05, 2.537458e-06, -7.782257e-08),
    13: (-34.96281, 1.432606e-03, 8.152553e-06, -2.088992e-06, -2.009944e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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

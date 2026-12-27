"""US10890738B2/embodiment-7: miniature camera lens, 5 elements, 5.92 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.92 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.533, None),  # 1: stop
    (1.591, 0.78, (1.545, 56.1)),
    (34.833, 0.264, None),
    (12.166, 0.22, (1.669, 19.5)),
    (3.232, 0.277, None),  # 5
    (0.0, 0.005, None),
    (-6.084, 0.23, (1.614, 26)),
    (-22.433, 1.078, None),
    (-9.234, 0.459, (1.669, 19.5)),
    (-4.159, 0.512, None),  # 10
    (-5.789, 0.3, (1.544, 56)),
    (7.261, 0.6, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.656, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30048, 8.6306e-03, 4.134e-03, 2.7547e-03, -4.196e-03, 2.7108e-03, 0.0, 0.0),
    3: (71.114, 3.3371e-02, -1.3464e-02, -7.1312e-03, 1.99e-02, -8.1604e-03, 0.0, 0.0),
    4: (89.714, 3.0759e-02, 4.5735e-02, -2.0701e-01, 4.94e-01, -4.587e-01, 1.3702e-01, 0.0),
    5: (-4.5455, 2.9596e-02, 1.5241e-01, -3.9208e-01, 1.0703e+00, -7.1133e-01, 0.0, 0.0),
    7: (-90.0, 2.4059e-02, 3.2985e-01, -6.6285e-01, 1.2897e+00, -1.0963e+00, 2.962e-01, 0.0),
    8: (-90.0, 1.3357e-01, 2.2924e-01, -4.0739e-01, 5.2608e-01, -2.7693e-01, 4.9952e-03, 0.0),
    9: (7.9829, 2.8226e-02, -2.0474e-02, 1.6618e-02, -3.3506e-03, -2.5451e-03, 1.358e-03, -1.8521e-04),
    10: (-42.831, -5.2368e-02, 2.6367e-02, -8.2719e-03, 9.2402e-03, -5.9646e-03, 1.6116e-03, -1.5722e-04),
    11: (0.13136, -1.914e-01, 1.788e-02, 7.0775e-02, -4.5956e-02, 1.3383e-02, -1.9058e-03, 1.0618e-04),
    12: (1.5912, -1.9648e-01, 8.3681e-02, -1.7915e-02, 3.4072e-04, 7.1865e-04, -1.6858e-04, 1.4433e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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

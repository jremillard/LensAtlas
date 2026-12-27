"""US8395853B2/table-19: miniature camera lens, 5 elements, 3 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.128605, 0.7, (1.535, 56.3)),  # 1
    (0.849184, 1.06, None),
    (0.0, 0.127, None),  # 3: stop
    (30.016594, 0.542, (1.633, 23.4)),
    (-4.594588, 0.07, None),  # 5
    (2.989648, 0.983, (1.678, 55.2)),
    (-1.84528, 0.093, None),
    (-1.538634, 0.364, (1.633, 23.4)),
    (8.485811, 0.716, None),
    (2.200097, 0.864, (1.53, 55.8)),  # 10
    (24.006622, 1.2, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.4, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 0.506, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.597103, -6.22953e-03, -3.12355e-03, -1.89971e-03, 2.20647e-04, 0.0),
    2: (-1.14363, 1.78331e-01, -4.40017e-02, 2.91929e-01, -3.51358e-01, 1.30021e-01),
    4: (0.0, 3.75334e-02, -1.62392e-03, 1.37997e-02, -2.54475e-02, 0.0),
    5: (-10.1563, -8.01553e-03, 1.45776e-04, 1.16539e-02, -4.69357e-03, 0.0),
    6: (-0.107704, 1.97041e-03, 3.34474e-03, -2.53235e-03, 0.0, 0.0),
    7: (-0.308481, -3.56945e-03, 4.94327e-03, -2.81634e-03, 5.04634e-04, 0.0),
    8: (-1.25454, 3.1112e-03, -3.69923e-03, -6.02411e-05, -1.01199e-03, 0.0),
    9: (8.69986, 1.21044e-03, 1.88298e-02, 1.06671e-05, -7.90867e-04, 0.0),
    10: (-4.21906, 3.24297e-02, -2.63725e-03, 4.89137e-04, -7.93394e-06, 0.0),
    11: (-1.0, 5.77113e-02, 1.80119e-03, -1.97523e-03, 3.28925e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

"""US9753254B2/embodiment-3: miniature camera lens, 4 elements, 6.63 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.63 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.309, 0.926, (1.544, 55.9)),  # 1
    (-7.83, 0.05, None),
    (0.0, 0.368, None),  # 3: stop
    (-1.502, 0.25, (1.639, 23.5)),
    (-3.965, 0.942, None),  # 5
    (4.728, 0.514, (1.639, 23.5)),
    (19.153, 2.096, None),
    (4.691, 0.316, (1.544, 55.9)),
    (2.308, 0.4, None),
    (0.0, 0.5, (1.517, 64.2)),  # 10
    (0.0, 0.537, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.3189, 2.1314e-02, 1.4089e-03, -5.2481e-03, 4.0521e-03, -1.2868e-03, 0.0),
    2: (-17.629, 1.0936e-02, -6.7941e-03, 7.633e-03, -6.2883e-03, 1.2659e-03, 0.0),
    4: (-0.54266, 3.5072e-01, -3.5741e-01, 3.3818e-01, -2.1239e-01, 5.9411e-02, 0.0),
    5: (-52.645, 1.7018e-01, -1.367e-01, 8.1185e-02, -2.6833e-02, -7.4235e-03, 7.2199e-03),
    6: (-7.3677, -4.3495e-02, -1.0826e-02, -2.3447e-03, -1.046e-03, -1.9758e-04, -5.4218e-04),
    7: (-90.0, -4.2313e-02, -5.0548e-03, -2.5175e-03, 3.9793e-04, -4.454e-04, 6.5017e-05),
    8: (-90.0, -1.0346e-01, -7.1745e-03, 9.182e-03, -2.3043e-03, 3.6738e-04, -1.7376e-05),
    9: (-14.795, -6.9766e-02, 2.5313e-05, 3.9498e-03, -8.3433e-04, 9.2321e-05, -4.2897e-06),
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

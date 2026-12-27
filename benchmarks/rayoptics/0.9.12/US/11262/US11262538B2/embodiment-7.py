"""US11262538B2/embodiment-7: miniature camera lens, 7 elements, 1.85 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.85 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.049, 0.95, (1.804, 46.6)),  # 1
    (3.237, 1.542, None),
    (7.88, 0.65, (1.544, 55.9)),
    (3.108, 2.002, None),
    (-2.615, 0.71, (1.544, 55.9)),  # 5
    (7.048, 0.386, None),
    (0.0, -0.336, None),
    (2.656, 1.873, (1.582, 30.2)),
    (-2.757, 0.427, None),
    (0.0, 0.372, None),  # 10: stop
    (14.742, 0.871, (1.639, 23.5)),
    (1.234, 0.03, (1.485, 53.2)),
    (1.142, 3.23, (1.544, 55.9)),
    (-2.91, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.633, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.0682, 5.201e-03, -1.7891e-03, 1.9485e-04, -7.2176e-06),
    4: (-1.9213, 1.0399e-02, -2.8216e-03, 2.4452e-04, 3.2255e-05),
    5: (-0.30021, 2.0303e-02, -5.4447e-03, 1.018e-03, -1.1445e-04),
    6: (-35.366, 3.8083e-02, -1.3645e-02, 9.6639e-04, 0.0),
    8: (-1.4367, 9.9618e-03, -3.5582e-03, 4.7984e-04, 0.0),
    9: (-4.5305, 5.8643e-03, 2.4719e-04, 4.5695e-04, 0.0),
    11: (41.76, 2.1997e-02, -1.2883e-02, 3.2395e-03, -4.0252e-04),
    12: (-0.85109, -1.4206e-02, -6.1092e-03, 1.2112e-04, -9.0798e-05),
    13: (-3.2158, 7.9724e-02, -1.7646e-02, 1.935e-04, 2.0976e-05),
    14: (-6.3266, -2.2822e-02, 5.7088e-03, -9.993e-04, 8.9125e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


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

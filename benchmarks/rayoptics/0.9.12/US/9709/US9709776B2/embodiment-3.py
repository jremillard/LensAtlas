"""US9709776B2/embodiment-3: camera lens, 6 elements, 10.64 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.64 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.667, None),  # 1: stop
    (2.741, 1.639, (1.544, 55.9)),
    (21.578, 0.239, None),
    (20.669, 0.25, (1.639, 23.5)),
    (5.624, 0.706, None),  # 5
    (-76.923, 0.412, (1.639, 23.5)),
    (22.046, 0.134, None),
    (13.247, 2.2, (1.544, 55.9)),
    (25.73, 1.216, None),
    (19.706, 0.694, (1.544, 55.9)),  # 10
    (3.725, 0.202, None),
    (25.794, 1.764, (1.639, 23.5)),
    (-88.339, 0.493, None),
    (0.0, 0.345, (1.517, 64.2)),
    (0.0, 0.38, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.05895, 1.589e-03, -2.2361e-04, 4.3334e-04, -1.2374e-04, 2.2772e-05, 0.0, 0.0),
    3: (90.0, -5.2939e-03, -5.8308e-04, 6.3359e-03, -3.7756e-03, 1.0139e-03, -1.0486e-04, 0.0),
    4: (89.799, -2.3016e-02, 1.6315e-02, 3.7605e-03, -6.353e-03, 2.0591e-03, -2.4501e-04, 0.0),
    5: (-1.4641, -9.9006e-03, 2.2302e-02, -2.3288e-03, -1.4855e-03, 2.6942e-04, 0.0, 0.0),
    6: (90.0, -2.3023e-03, 5.529e-03, 4.0094e-03, -2.6329e-03, 6.3474e-04, -6.6888e-05, 0.0),
    7: (66.519, 3.0937e-04, 4.9138e-03, 2.1381e-03, -1.3898e-03, 3.5156e-04, -3.9688e-05, 0.0),
    8: (25.817, 6.5712e-04, 7.211e-04, 7.8495e-05, 0.0, 0.0, 0.0, 0.0),
    9: (-8.427, -2.5994e-04, 2.1448e-04, -4.2925e-05, 0.0, 0.0, 0.0, 0.0),
    10: (29.378, -3.2851e-02, -3.6064e-03, 2.462e-03, -4.0408e-04, 1.3844e-05, 2.6644e-06, -1.891e-07),
    11: (-0.40266, -4.0133e-02, 3.2e-03, 9.5742e-04, -3.1231e-04, 3.7562e-05, -2.1371e-06, 4.8404e-08),
    12: (58.552, -1.8095e-02, 7.6026e-03, -1.5094e-03, 1.5869e-04, -9.8999e-06, 3.5226e-07, -6.437e-09),
    13: (-90.0, -2.0123e-02, 6.2807e-03, -1.0107e-03, 9.1568e-05, -4.9274e-06, 1.4504e-07, -1.8303e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

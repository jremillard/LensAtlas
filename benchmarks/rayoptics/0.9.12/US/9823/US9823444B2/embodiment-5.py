"""US9823444B2/embodiment-5: miniature camera lens, 5 elements, 1.968 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.968 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (107.5451, 2.43808, (1.565, 58)),  # 1
    (3.17339, 1.793157, None),
    (16.94447, 1.30691, (1.565, 58)),
    (2.38963, 0.886892, None),
    (4.25739, 6.39623, (1.808088, 25.0505)),  # 5
    (3.97627, 0.177141, None),
    (0.0, 0.05, None),  # 7: stop
    (5.32591, 1.177915, (1.565, 58)),
    (-3.78655, 0.05, None),
    (4.04502, 3.080789, (1.565, 58)),  # 10
    (-12.8138, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.864961, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (50.0, -2.28313e-03, -1.55345e-04, -3.91726e-06, -5.26733e-08, 9.22023e-09, -4.34755e-09),
    2: (-0.242721, 1.03367e-04, -3.22202e-05, -2.54393e-06, -2.37618e-07, 1.15223e-09, 2.82389e-09),
    3: (0.9009, 1.67576e-03, 3.84566e-04, -1.22292e-04, -1.11653e-05, 1.38526e-15, 3.30865e-18),
    4: (-0.256841, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.468926, -4.85202e-03, 3.42826e-03, -6.01118e-03, 1.46335e-03, 7.86621e-19, 4.69878e-21),
    9: (0.780005, -4.32724e-03, -2.31286e-03, 8.31799e-04, -7.46501e-04, -2.21631e-18, -2.29935e-20),
    10: (1.813241, -8.3763e-04, -1.89667e-04, -2.29379e-04, 4.00638e-06, 1.2017e-16, 1.19888e-18),
    11: (-48.58631, 6.62766e-03, 1.24279e-03, -2.29052e-05, 2.09621e-05, -8.18231e-17, -1.67951e-18),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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

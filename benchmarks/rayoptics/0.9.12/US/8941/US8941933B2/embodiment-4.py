"""US8941933B2/embodiment-4: miniature camera lens, 4 elements, 1.92 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.92 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.114, None),  # 1: stop
    (0.833, 0.483, (1.565, 54)),
    (5.272, 0.243, None),
    (-1.171, 0.19, (1.65, 21.4)),
    (6.221, 0.03, None),  # 5
    (4.721, 0.312, (1.565, 54.5)),
    (-0.978, 0.03, None),
    (2.194, 0.557, (1.535, 55.7)),
    (0.859, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 0.179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.36441, -7.0737e-02, -8.0265e-01, 3.8226e+00, -2.1392e+01, 3.6587e+01, -8.2236e+01, 0.0),
    3: (7.503, -3.4798e-01, -2.7351e+00, 1.1838e+01, -9.7736e+01, 1.8572e+02, 8.0622e+00, 0.0),
    4: (-20.0, -5.2413e+00, 3.438e+01, -2.5817e+02, 1.0851e+03, -1.9048e+03, 8.9157e+02, 0.0),
    5: (-19.994, -3.0079e+00, 6.5309e+00, -1.7232e+01, 5.8387e+01, -2.5285e+01, 1.8118e+01, 0.0),
    6: (-3.8139, 9.3631e-01, -2.1209e+01, 1.7023e+02, -8.1928e+02, 2.3464e+03, -3.6997e+03, 2.4556e+03),
    7: (-0.82617, -9.2621e-02, 5.4861e+00, -1.5237e+01, 1.9491e+01, -1.209e+01, 2.0476e+00, 1.9389e-01),
    8: (-6.5514, -2.4481e+00, 7.0769e+00, -1.1179e+01, 1.4208e+01, -1.598e+01, 1.1984e+01, -3.9355e+00),
    9: (-3.5494, -1.2572e+00, 3.0285e+00, -5.7043e+00, 7.2241e+00, -5.7505e+00, 2.5444e+00, -4.7015e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

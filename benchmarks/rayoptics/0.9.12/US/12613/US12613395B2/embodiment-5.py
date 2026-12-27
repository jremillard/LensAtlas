"""US12613395B2/embodiment-5: wide-angle lens, 6 elements, 3.47 mm, f/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.47 / 1.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.2766, 0.7, (1.806, 40.7)),  # 1
    (6.8929, 3.3, None),
    (41.7735, 0.7, (1.619, 63.9)),
    (4.6829, 2.018, None),
    (8.6079, 5.0, (1.821, 24.1)),  # 5
    (15.0219, 0.681, None),
    (0.0, -0.063, None),  # 7: stop
    (0.0, 5.0, (1.619, 63.9)),
    (-6.0575, 0.309, None),
    (0.0, 0.296, None),  # 10
    (5.9776, 3.555, (1.619, 63.9)),
    (-6.8484, 0.106, None),
    (-6.1324, 2.251, (1.821, 24.1)),
    (200.0, 1.609, None),
    (0.0, 0.9, (1.517, 64.2)),  # 15
    (0.0, 2.737, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (14.0637, 1.03307e-03, -4.27228e-05, 9.31663e-07, -1.01963e-08, 4.50427e-11),
    2: (-0.80694, 1.82272e-03, -1.3609e-05, 1.09724e-06, -1.1409e-07, 3.65124e-09),
    3: (0.0, 2.05855e-03, -3.60718e-04, 2.2603e-05, -6.64834e-07, 7.32687e-09),
    4: (-1.50724, 4.52277e-03, -4.58972e-04, 2.72774e-05, -2.97092e-08, -1.50237e-08),
    5: (0.806815, 7.35544e-04, -5.16986e-07, -1.60549e-06, 1.36219e-07, -3.37366e-09),
    6: (0.0, 4.90616e-03, 1.42814e-04, 1.15956e-05, -3.23849e-06, 1.21488e-07),
    8: (0.0, 4.08677e-03, 5.71805e-05, -2.20581e-07, -1.31464e-06, 4.89535e-08),
    9: (-0.289641, -2.7167e-04, 1.92462e-05, -1.91988e-06, 1.35599e-08, 2.59959e-09),
    11: (-0.424288, -2.41022e-04, 3.34984e-05, -2.50529e-06, 9.63023e-08, -2.29171e-09),
    12: (-1.20132, -2.42557e-03, 4.97685e-04, -4.07427e-05, 1.90118e-06, -3.69375e-08),
    13: (-2.09753, 1.20481e-04, 2.23866e-04, -2.78994e-05, 1.73056e-06, -3.92414e-08),
    14: (0.0, 3.86482e-03, -4.81748e-05, -2.86601e-06, 4.74341e-07, -1.02499e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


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

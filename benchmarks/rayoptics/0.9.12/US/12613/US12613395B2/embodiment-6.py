"""US12613395B2/embodiment-6: wide-angle lens, 6 elements, 3.02 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.02 / 1.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.5684, 0.7, (1.693, 53.2)),  # 1
    (3.9203, 3.3, None),
    (58.8766, 0.7, (1.693, 53.2)),
    (5.4617, 1.499, None),
    (9.6259, 4.2, (1.821, 24.1)),  # 5
    (26.4418, 0.391, None),
    (0.0, 0.18, None),  # 7: stop
    (-32.9709, 2.279, (1.619, 63.9)),
    (-5.3551, 0.934, None),
    (0.0, 0.921, None),  # 10
    (5.5823, 3.552, (1.619, 63.9)),
    (-5.3737, 0.119, None),
    (-4.3128, 2.435, (1.821, 24.1)),
    (-11.574, 1.399, None),
    (0.0, 0.9, (1.517, 64.2)),  # 15
    (0.0, 2.483, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.02863, 8.5047e-04, -5.03088e-05, 1.47123e-06, -2.11476e-08, 1.19826e-10),
    2: (-1.25933, 1.60811e-03, 3.35012e-05, -3.32058e-06, 1.06216e-09, 1.04702e-08),
    3: (0.0, 1.66394e-03, -3.93375e-04, 3.81201e-05, -1.69631e-06, 2.57924e-08),
    4: (0.520485, 6.54493e-03, -6.37072e-04, 8.47441e-05, -7.31489e-06, 4.8143e-07),
    5: (1.88829, 2.32648e-03, -9.92208e-05, 2.28829e-06, -3.37111e-07, 3.30472e-08),
    6: (0.0, 6.71712e-03, 2.12281e-04, 3.99017e-05, -1.6003e-05, 9.9629e-07),
    8: (0.0, 5.01872e-03, 2.12946e-04, -6.74401e-06, -5.64343e-06, 3.75481e-07),
    9: (0.09063, -1.65774e-03, 1.26432e-04, -4.16758e-06, -9.82497e-07, 6.3671e-08),
    11: (-1.13751, -1.37942e-03, 1.37837e-04, -5.49154e-06, -1.11425e-07, -3.76722e-09),
    12: (-0.681165, -4.27513e-03, 7.45565e-04, -4.93187e-05, 1.50618e-06, -9.72893e-09),
    13: (-1.51657, 1.2427e-03, 1.81852e-04, -4.03423e-05, 3.47741e-06, -8.3716e-08),
    14: (-36.6925, 3.6167e-03, 1.9066e-04, -4.41329e-05, 2.99501e-06, -4.29785e-08),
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

"""US11347030B2/table-43: miniature camera lens, 7 elements, 4.431 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.431 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (0.0, -0.094, None),
    (3.205, 0.466, (1.678, 55.3)),
    (19.147, 0.05, None),
    (29.478, 0.603, (1.545, 56)),  # 5
    (-15.167, 0.064, None),
    (4.972, 0.27, (1.671, 19.5)),
    (2.959, 0.486, None),
    (40.884, 0.486, (1.545, 56)),
    (-7.986, 0.257, None),  # 10
    (-1.646, 0.337, (1.671, 19.5)),
    (-2.375, 0.095, None),
    (2.131, 0.635, (1.545, 56)),
    (4.027, 0.383, None),
    (2.887, 0.747, (1.545, 56)),  # 15
    (1.697, 0.319, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.6, None),
    (0.0, -0.002598, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    3: (0.0, -3.33453e-02, 2.21206e-03, -2.87575e-02, 1.64859e-02, -2.75046e-03, 0.0, 0.0, 0.0),
    4: (0.0, -6.59874e-02, -6.54625e-04, 2.59976e-02, -1.59665e-02, 3.12712e-03, 0.0, 0.0, 0.0),
    5: (0.0, -1.39071e-02, -7.27079e-03, 7.34537e-02, -5.23493e-02, 1.39528e-02, -1.252e-03, 0.0, 0.0),
    6: (0.0, 1.77924e-02, -1.0558e-02, -8.42516e-03, 4.91074e-03, -1.02281e-03, 1.94067e-04, 0.0, 0.0),
    7: (0.0, -6.51317e-02, 1.21691e-02, -1.26592e-02, 5.00387e-03, 1.51365e-03, -5.56235e-04, 0.0, 0.0),
    8: (0.0, -7.50044e-02, 3.71948e-02, -3.26568e-02, 2.21537e-02, -7.80729e-03, 1.20591e-03, 0.0, 0.0),
    9: (0.0, -3.88245e-02, 3.05634e-03, -2.36015e-03, -4.55367e-03, 1.59262e-03, 2.33908e-04, 0.0, 0.0),
    10: (0.0, -7.80156e-02, 6.19215e-02, -6.76501e-02, 4.93059e-02, -1.83492e-02, 2.65054e-03, 0.0, 0.0),
    11: (0.0, 4.59427e-02, 4.3334e-02, -6.56422e-02, 7.27541e-02, -3.72528e-02, 8.88956e-03, -8.01808e-04, 0.0),
    12: (0.0, -1.39717e-02, 4.25585e-03, 2.10136e-02, -1.57416e-02, 6.98548e-03, -1.80096e-03, 1.90153e-04, 0.0),
    13: (-1.0, -3.91461e-02, -7.45644e-03, 4.00291e-03, -1.53258e-03, 3.02585e-04, -2.9427e-05, 1.24868e-06, 0.0),
    14: (0.0, 4.51843e-02, -5.12982e-02, 1.95552e-02, -4.87089e-03, 7.40813e-04, -5.97926e-05, 1.9311e-06, 0.0),
    15: (-1.0, -1.33823e-01, 3.52857e-02, -6.17338e-03, 8.75308e-04, -8.79522e-05, 4.94928e-06, -1.12493e-07, 0.0),
    16: (-1.0, -1.44219e-01, 5.07328e-02, -1.49682e-02, 3.19899e-03, -4.40498e-04, 3.63818e-05, -1.63487e-06, 3.06948e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

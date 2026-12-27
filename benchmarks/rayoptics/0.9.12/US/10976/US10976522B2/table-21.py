"""US10976522B2/table-21: camera lens, 6 elements, 11 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 11 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.829, 7.732, (1.55332, 71.7)),  # 1
    (6.183, 1.325, None),
    (64.504, 2.223, (1.82115, 24.1)),
    (14.108, 5.307, None),
    (0.0, 0.18, None),  # 5: stop
    (5.843, 1.326, (1.55332, 71.7)),
    (30.876, 0.1, None),
    (12.836, 1.6, (1.55032, 75.5)),
    (-13.093, 0.7, (1.92119, 24)),
    (30.572, 0.1, None),  # 10
    (6.037, 3.012, (1.55332, 71.7)),
    (-6.765, 2.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.0, -6.73968e-07, 2.28553e-06, -1.18627e-06, 5.1962e-08, -9.79625e-10, 7.92505e-12, -1.38974e-14, -8.49025e-17),
    2: (-1.0, 1.88495e-03, -3.12348e-04, 1.27492e-05, 1.38634e-06, -1.1541e-07, 2.30718e-09, 0.0, 0.0),
    3: (-1.0, 8.18262e-03, -1.01357e-03, 7.75466e-05, -3.11619e-06, 4.97278e-08, 0.0, 0.0, 0.0),
    4: (-1.0, 1.014e-02, -2.0325e-03, 1.96738e-04, -9.93824e-06, 2.04916e-07, 0.0, 0.0, 0.0),
    6: (0.0, -3.07212e-03, 8.04937e-03, -1.20644e-02, 8.50351e-03, -2.42048e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.65885e-03, -3.49008e-04, 1.1675e-03, -5.18442e-04, 4.86992e-05, 0.0, 0.0, 0.0),
    11: (0.0, -1.74966e-03, -1.58221e-04, 1.00942e-04, -8.96702e-06, 2.37046e-07, 0.0, 0.0, 0.0),
    12: (0.0, -2.10257e-02, 5.31297e-03, -8.43334e-04, 7.78481e-05, -2.74338e-06, 0.0, 0.0, 0.0),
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

"""US8208207B2/table-7: miniature camera lens, 6 elements, 4.17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.936, 0.6, (1.85135, 40.1)),  # 1
    (4.707, 1.517, None),
    (6.671, 1.402, (2.00178, 19.3)),
    (10.441, 13.72, None),
    (0.0, 0.0, None),  # 5: stop
    (4.927, 1.783, (1.61881, 63.8)),
    (-12.057, 0.1, None),
    (3.791, 1.051, (1.4971, 81.6)),
    (9.448, 0.6, (2.001, 29.1)),
    (2.919, 2.885, None),  # 10
    (41.467, 1.597, (1.54358, 55.7)),
    (-13.174, 1.975, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.51, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 15
    (0.0, 0.589589, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.182e-05, 3.958e-05, -1.687e-06, 2.026e-08),
    2: (0.0, -1.613e-03, 4.409e-05, 6.701e-06, -4.133e-07),
    3: (0.0, -1.543e-03, -7.977e-05, 8.537e-06, -2.111e-07),
    4: (0.0, -1.167e-03, -9.982e-05, 9.934e-06, -2.712e-07),
    6: (0.0, -8.745e-04, -9.255e-05, 2.505e-06, 0.0),
    7: (0.0, -2.101e-04, 3.196e-05, 0.0, 0.0),
    8: (0.0, -1.403e-03, 1.742e-05, 5.717e-06, 0.0),
    11: (0.0, 5.228e-04, -5.419e-05, -1.733e-06, 0.0),
    12: (0.0, 1.016e-03, -9.574e-05, -1.942e-07, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

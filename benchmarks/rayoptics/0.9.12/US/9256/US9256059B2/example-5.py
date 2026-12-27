"""US9256059B2/example-5: camera lens, 18 elements, 18.36 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 18.36 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.16, 2.3, (1.72916, 54.67)),  # 1
    (22.528, 6.58, None),
    (49.006, 0.08, (1.514, 53)),
    (34.972, 1.8, (1.72916, 54.67)),
    (20.582, 6.82, None),  # 5
    (140.113, 2.83, (1.8042, 46.5)),
    (26.861, 0.08, (1.514, 53)),
    (22.282, 6.38, None),
    (38.568, 5.53, (1.68893, 31.16)),
    (-174.256, 27.19, None),  # 10
    (45.249, 2.0, (1.83512, 41.83)),
    (23.574, 0.01, (1.514, 42.8)),
    (23.574, 3.39, (1.62745, 50.43)),
    (-229.978, 6.13, None),
    (0.0, 1.9, None),  # 15: stop
    (20.4, 6.36, (1.55344, 50.79)),
    (-26.81, 0.01, (1.514, 42.8)),
    (-26.81, 2.5, (1.83481, 42.72)),
    (-85.945, 1.0, None),
    (55.65, 2.0, (1.83492, 42.42)),  # 20
    (12.055, 0.01, (1.514, 42.8)),
    (12.055, 6.97, (1.50026, 80.83)),
    (-20.892, 0.01, (1.514, 42.8)),
    (-20.892, 2.0, (1.755, 47.38)),
    (62.339, 1.23, None),  # 25
    (1000.024, 4.18, (1.58313, 59.39)),
    (-23.764, 37.73, None),
    (0.0, 1.9, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.652, 1.46e-05, 1.409e-08, -7.462e-11, 1.315e-13, -2.952e-17, -9.759e-21),
    8: (-4.451, 3.729e-05, -1.113e-07, 3.954e-11, 1.091e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.144e-05, 2.084e-07, 1.101e-09, 1.498e-11, 0.0, 0.0),
    27: (-12.499, -9.038e-05, 1.124e-06, -7.338e-09, 5.385e-11, 0.0, 0.0),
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

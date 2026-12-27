"""US8670192B2/example-23: camera lens, 5 elements, 4.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.94 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-18.1647, 1.196, (1.58913, 61.1)),  # 1
    (3.3716, 1.5789, None),
    (0.0, 0.2, None),  # 3: stop
    (6.8045, 3.4856, (1.804, 46.6)),
    (-6.6946, 2.2825, None),  # 5
    (-2.8582, 0.7, (1.61396, 25.5)),
    (6.4984, 0.15, None),
    (4.4629, 1.7309, (1.53389, 56)),
    (-5.4406, 0.2, None),
    (6.2267, 1.6, (1.53389, 56)),  # 10
    (-17.0396, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.5523, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.4211837e-03, -6.6506399e-04, -3.3063392e-04, -1.3399201e-05, 4.2381676e-05, 2.1247127e-05, -3.7023348e-05, -4.1007793e-06),
    7: (-1.0, -1.782038e-03, -1.544117e-03, -2.6462657e-04, 7.5208098e-05, 9.1039949e-06, -1.9756776e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.0932246e-04, 3.5133445e-03, 2.9781696e-05, -4.7734893e-05, -1.8416536e-05, -4.2864122e-07, -1.3917747e-05, 7.1683756e-06),
    9: (-6.247, -4.1032088e-03, -2.1019828e-04, 2.3298508e-05, 2.8532085e-04, 6.582785e-05, 4.5148009e-05, 0.0, 0.0),
    10: (-1.0, -3.4705258e-03, -3.904806e-04, -1.986714e-05, 2.9613758e-06, 3.5450799e-05, 4.1612595e-05, 0.0, 0.0),
    11: (-1.0, 2.4005343e-03, 2.7149844e-04, -1.228362e-04, -1.0031051e-04, 1.5002814e-05, 7.2667201e-05, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

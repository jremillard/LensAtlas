"""US10054791B2/example-2: wide-angle lens, 6 elements, 3.35 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.35 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.3783, 1.0112, (1.58313, 59.38)),  # 1
    (3.1881, 2.5131, None),
    (-13.4465, 2.5001, (1.8061, 40.93)),
    (-8.0867, 1.67, None),
    (0.0, 0.2499, None),  # 5: stop
    (63.953, 0.8632, (1.92286, 18.9)),
    (15.0562, 1.6101, None),
    (10.5055, 2.0399, (1.8061, 40.93)),
    (-7.6909, 0.1549, None),
    (10.4629, 2.8474, (1.61881, 63.85)),  # 10
    (-4.9605, 0.2699, None),
    (-4.2728, 0.8, (1.92286, 18.9)),
    (-25.9702, 4.302, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0015654, -5.8089014e-05, 1.7351094e-06, 5.0519007e-08, 3.2883104e-10, -4.0227881e-11, -2.2293092e-12),
    2: (-0.01965248, -2.8201766e-04, 2.3925431e-05, -2.6455255e-06, -9.3781604e-07, -2.4352323e-08, 4.7205806e-09),
    3: (3.987405, -2.4589817e-05, -1.4718131e-04, 3.3461694e-05, -2.5125247e-06, -2.1118172e-07, 4.6863149e-08),
    4: (-3.9118623, -1.3639095e-04, 3.5103502e-05, 7.6640931e-06, -2.0643524e-06, -1.5804988e-08, 7.0019599e-08),
    8: (-3.3378548, 3.4548187e-04, -9.7186039e-05, -3.0722073e-06, -1.7446341e-06, 3.2937745e-07, -5.3243745e-08),
    9: (-1.065770611, -1.0411375e-04, -5.3459088e-05, 1.0501901e-07, -8.1956928e-07, -3.2259681e-08, -1.3452632e-09),
    10: (-0.59058586, -4.2403539e-05, -4.4562616e-06, 7.9299463e-07, 3.3983273e-08, 4.1915724e-08, -7.9359766e-09),
    11: (-0.02930078, 1.7967529e-05, 1.3278971e-05, 6.4335672e-07, -4.4569123e-08, 2.3208298e-08, -7.7610359e-09),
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

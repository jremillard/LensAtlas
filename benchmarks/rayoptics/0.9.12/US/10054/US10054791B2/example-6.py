"""US10054791B2/example-6: wide-angle lens, 6 elements, 3.328 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.328 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.3777, 1.01, (1.58313, 59.38)),  # 1
    (3.3214, 2.447, None),
    (-14.6002, 1.9, (1.8061, 40.93)),
    (-9.79, 1.59, None),
    (0.0, 0.25, None),  # 5: stop
    (10.6791, 0.8, (1.92286, 18.9)),
    (7.459, 2.318, None),
    (8.5434, 2.412, (1.6516, 58.55)),
    (-6.9284, 0.155, None),
    (6.7792, 3.453, (1.497, 81.54)),  # 10
    (-5.3799, 0.572, None),
    (-4.224, 0.8, (1.92286, 18.9)),
    (-20.4123, 3.1282, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0388813, -5.8026923e-05, 1.6829806e-06, 1.124745e-07, 1.8703198e-10, -3.8167564e-11, -2.2944987e-12),
    2: (-0.01972084, -2.8184824e-04, 2.1929698e-05, -2.8553381e-06, -1.0399483e-06, -2.4352323e-08, 1.3279288e-08),
    3: (3.9920557, -2.4637941e-05, -1.4719627e-04, 3.3460159e-05, -2.5241465e-06, -7.1887757e-08, 2.3973346e-08),
    4: (-3.9130832, -1.3499903e-04, 3.5082499e-05, 7.4142118e-06, -2.4316303e-06, 2.3743904e-07, 2.101675e-08),
    8: (-3.4001174, 3.4410756e-04, -9.7140471e-05, -3.0047668e-06, -1.9130765e-06, 3.5028996e-07, -6.0558079e-08),
    9: (-1.066650853, -1.0417861e-04, -5.3433764e-05, 1.1527252e-07, -7.9849999e-07, 6.3559364e-09, -6.9329469e-09),
    10: (-0.58885217, -4.2394618e-05, -4.4436767e-06, 8.0670541e-07, 1.282415e-08, 5.0995653e-10, -5.2398882e-09),
    11: (-0.03189745, 1.7903684e-05, 1.3280146e-05, 6.5988611e-07, -4.0629926e-08, 8.3273147e-09, -6.6713943e-09),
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

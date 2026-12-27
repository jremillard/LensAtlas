"""US10126534B2/example-3: wide-angle lens, 10 elements, 2.425 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.425 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.55872, 0.676, (1.95906, 17.47)),  # 1
    (3.43525, 1.258, None),
    (56.34361, 0.563, (1.53112, 55.3)),
    (3.6822, 2.697, None),
    (-8.38112, 1.014, (1.59282, 68.62)),  # 5
    (3.88057, 0.291, None),
    (4.75732, 2.187, (1.883, 40.76)),
    (-7.43526, 1.466, None),
    (0.0, 0.225, None),  # 9: stop
    (16.05518, 0.901, (1.53112, 55.3)),  # 10
    (-4.71312, 0.225, None),
    (-6.10781, 0.58, (1.72916, 54.68)),
    (3.56924, 2.157, (1.497, 81.54)),
    (-5.1092, 0.225, None),
    (6.34282, 2.007, (1.53112, 55.3)),  # 15
    (-3.91665, 0.225, None),
    (-6.02267, 0.563, (1.89286, 20.36)),
    (6.43128, 2.359, (1.497, 81.54)),
    (-5.17001, 3.005, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 0.0, 6.8622883e-02, -2.5046668e-02, -3.9967733e-03, 4.0062857e-03, -5.3850326e-05, -3.5599887e-04, 3.017913e-05, 1.6710953e-05, -2.6889001e-06),
    4: (-6.1426957, 1.867901e-03, 7.9256994e-02, 1.4390872e-03, -2.4325185e-02, 5.4112362e-03, 4.4424823e-03, -1.7945312e-03, -1.7467051e-04, 1.3664239e-04, -1.3417545e-05),
    10: (0.0, 3.1979301e-17, -7.7359788e-03, -6.8594487e-03, 2.7929455e-03, -3.6218995e-03, 2.3109076e-03, 1.1385312e-03, -2.8170239e-03, 1.3900346e-03, -2.8346564e-04),
    11: (0.0, -3.3666899e-17, -9.6445245e-03, -2.7623004e-03, -3.2622984e-03, 2.5480347e-03, 3.651996e-03, -5.6724128e-03, 2.2116376e-03, -6.1312055e-05, -1.1695468e-04),
    15: (0.0, 4.2655928e-18, -4.6116698e-03, 2.2007678e-04, 1.0562675e-03, -1.8206695e-03, 1.184212e-03, -2.2481451e-04, -1.3035129e-04, 7.5241995e-05, -1.122797e-05),
    16: (0.0, 8.5311857e-18, 3.6555112e-03, -3.571518e-03, 5.4521856e-03, -4.7621299e-03, 1.6920898e-03, 3.3052739e-04, -5.0542219e-04, 1.643246e-04, -1.8554583e-05),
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

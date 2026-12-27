"""US10295799B2/example-5: miniature camera lens, 4 elements, 6.7 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.7 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.7178, 2.6, (1.90366, 31.31)),  # 1
    (0.0, 0.4, None),
    (-4.5497, 0.6, (1.6336, 23.61)),
    (4.2626, 0.4, None),
    (0.0, 0.55, None),  # 5: stop
    (-5.1323, 0.9845, (1.53114, 55.44)),
    (-3.9711, 0.1, None),
    (2.6952, 0.9845, (1.53114, 55.44)),
    (0.0, 0.2, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 4.0228, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.0317518e-02, -5.6176171e-02, 1.0368302e-01, -1.0766475e-01, 5.8215157e-02, -1.2952933e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -2.8059435e-02, 7.6316425e-02, -1.6668178e-01, 1.3927356e-01, -6.6113234e-02, 8.2047902e-03, 3.3686394e-04, 4.4418626e-04, 2.0987693e-04, -1.2399261e-05, -4.2417492e-05, -3.5757876e-05, -4.3789714e-05, -2.7674809e-05, 3.208482e-06, 4.6634626e-06, 2.1672013e-06, -1.4125527e-06),
    7: (-1.0, -9.6227148e-02, 4.3106121e-04, 9.4335772e-03, 9.1044415e-03, -1.4764977e-02, 3.272521e-03, 5.3705053e-05, 1.4807411e-05, -9.7801377e-06, -1.1255292e-05, -7.0888662e-06, -2.8267316e-06, -5.9104061e-07, -4.7439131e-07, 3.1717749e-08, -7.3304478e-08, -9.6322681e-09, 1.2252155e-08),
    8: (0.1600226, -9.1611838e-02, -9.0585039e-03, 3.3663072e-02, -1.7744225e-02, 2.1039139e-03, 3.3215051e-04, 6.4162667e-05, 4.7716297e-06, -1.7862674e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-4573941.2, -2.1713754e-02, 2.939415e-02, -3.1919195e-02, 5.3639453e-03, 3.2377555e-03, -4.0406654e-05, -3.7748124e-04, -2.7536148e-04, 1.3033542e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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

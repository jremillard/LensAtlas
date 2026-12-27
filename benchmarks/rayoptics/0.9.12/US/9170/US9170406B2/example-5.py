"""US9170406B2/example-5: wide-angle lens, 27 elements, 10.35 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 10.35 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (267.065, 4.0, (1.88, 38.47)),  # 1
    (40.8188, 16.169, None),
    (57.1949, 3.0, (1.88, 40)),
    (30.3582, 19.373, None),
    (-73.3039, 1.2, (1.83378, 37.04)),  # 5
    (107.7748, 2.14, (1.88, 21)),
    (141.2687, 2.748, None),
    (-3187.4185, 11.082, (1.75906, 52.09)),
    (176.7544, 0.888, None),
    (155.9184, 14.922, (1.84605, 43.39)),  # 10
    (-68.7936, 1.0, None),
    (252.3969, 13.649, (1.435, 68.66)),
    (-51.717, 0.15, None),
    (-51.5124, 1.2, (1.88, 34.49)),
    (-101.379, 0.15, None),  # 15
    (116.5514, 11.403, (1.88, 39.98)),
    (57.5152, 10.196, (1.51176, 57.92)),
    (2270.6872, 7.16, None),
    (-150.6477, 7.678, (1.47234, 84.25)),
    (-55.8512, 0.15, None),  # 20
    (362.9012, 5.775, (1.5684, 69.48)),
    (-133.9193, 1.5, None),
    (58.8701, 1.2, (1.74162, 53.34)),
    (29.6264, 5.178, None),
    (-570.4583, 1.2, (1.79321, 48.68)),  # 25
    (58.352, 14.7, None),
    (84.6042, 2.613, (1.88, 31.7)),
    (51378.915, 28.28, None),
    (-38.5634, 1.2, (1.4946, 77.33)),
    (65.6509, 3.437, (1.88, 40)),  # 30
    (-209.5285, 21.59, None),
    (0.0, 0.15, None),  # 32: stop
    (324.6855, 2.252, (1.44678, 86.42)),
    (-154.7983, 0.15, None),
    (97.7394, 1.986, (1.78661, 27.45)),  # 35
    (326.0532, 17.359, None),
    (108.8754, 4.823, (1.53785, 74.18)),
    (-29.3423, 1.2, (1.75907, 41.25)),
    (-112.2575, 16.473, None),
    (55.7763, 4.783, (1.60812, 63.37)),  # 40
    (-45.7252, 0.15, None),
    (43.7635, 6.148, (1.58727, 66.57)),
    (-25.0218, 1.2, (1.88, 40)),
    (23.1268, 1.454, None),
    (41.6929, 7.27, (1.49393, 68.18)),  # 45
    (-17.087, 1.2, (1.88, 40)),
    (272.4848, 3.574, None),
    (160.7191, 8.704, (1.54105, 73.69)),
    (-22.4676, 0.0, None),
    (0.0, 3.7, (1.51633, 64.14)),  # 50
    (0.0, 29.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.3613497e-06, -2.387385e-09, 1.4025775e-12, -4.5541124e-16, 7.4972779e-20),
    3: (0.0, -4.4810772e-06, -2.3563937e-10, 1.6772162e-12, -8.1799892e-16, 1.2091634e-19),
    23: (0.0, 7.3113775e-07, 1.2963986e-09, -4.9580412e-12, 1.0519931e-14, -7.9086052e-18),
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

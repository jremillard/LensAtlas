"""US11841486B2/example-18: camera lens, 18 elements, 32.025 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 32.025 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-633.25261, 2.0, (1.59551, 39.24)),  # 1
    (38.00665, 12.863, None),
    (-54.28519, 1.85, (1.801, 34.97)),
    (95.0085, 10.922, (1.713, 53.87)),
    (-67.98194, 0.1, None),  # 5
    (95.72298, 6.765, (2.00272, 19.32)),
    (-251.63874, 1.0, None),
    (-246.42407, 6.991, (1.801, 34.97)),
    (-53.58723, 1.61, (1.69895, 30.13)),
    (99.80167, 0.909, None),  # 10
    (137.54054, 10.681, (1.62041, 60.29)),
    (-52.34651, 2.01, (1.60342, 38.03)),
    (-414.7579, 0.1, None),
    (143.20008, 3.225, (1.6968, 55.53)),
    (366.55185, 0.462, None),  # 15
    (51.74239, 6.881, (1.91082, 35.25)),
    (180.97539, 0.26, None),
    (35.24471, 11.944, (1.816, 46.62)),
    (-93.14313, 1.01, (1.72825, 28.46)),
    (79.60733, 0.642, None),  # 20
    (118.00563, 1.3, (1.85896, 22.73)),
    (22.08603, 7.0, None),
    (0.0, 10.027, None),  # 23: stop
    (-18.33819, 1.7, (1.68948, 31.02)),
    (-31.12948, 0.1, None),  # 25
    (111.28451, 5.8, (1.8707, 40.73)),
    (-25.06585, 1.22, (1.69895, 30.13)),
    (182.89249, 6.206, (1.816, 46.62)),
    (-28.43888, 1.5, None),
    (-125.00563, 1.3, (1.51742, 52.43)),  # 30
    (0.0, 11.118, None),
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 1.317, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.0, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    24: (0.0, 7.6509788e-05, -1.2736248e-06, 5.077864e-08, -1.3097284e-09, 2.062387e-11, -2.0059301e-13, 1.1722812e-15, -3.7566167e-18, 5.0432936e-21),
    25: (0.0, 8.6420274e-05, -6.0388926e-07, 1.1474585e-08, -7.5854198e-11, -1.633177e-12, 3.9524334e-14, -3.5644909e-16, 1.5341315e-18, -2.6183645e-21),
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

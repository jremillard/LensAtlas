"""US9491348B2/example-1: camera lens, 7 elements, 53.61 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 53.61 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-46.604, 3.78, (1.58144, 40.9)),  # 1
    (40.397, 7.54, (1.72916, 54.7)),
    (-58.437, 0.4, None),
    (32.361, 1.6, (1.846663, 23.8)),
    (23.982, 5.44, (1.768015, 49.2)),  # 5
    (127.461, 2.78, None),
    (0.0, 2.81, None),  # 7: stop
    (229.883, 1.0, (1.487489, 70.4)),
    (21.728, 13.67, None),
    (43.205, 12.0, (1.592014, 67)),  # 10
    (-44.134, 12.35, None),
    (-18.057, 1.2, (1.69895, 30.1)),
    (-39.016, 11.78, None),
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.72026e-06, -6.13511e-09, 3.19538e-11, -5.08717e-14),
    8: (0.0, -1.53071e-05, 5.95902e-08, -1.03151e-10, -1.18635e-13),
    9: (0.0, -1.66843e-05, 5.20407e-08, 3.77076e-12, -6.66338e-13),
    10: (0.0, 4.5895e-06, -1.29121e-08, 7.03681e-11, -6.07907e-13),
    11: (0.0, -3.28037e-06, -2.72677e-08, 9.31069e-11, -5.99753e-13),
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

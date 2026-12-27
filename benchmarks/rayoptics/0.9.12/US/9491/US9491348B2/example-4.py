"""US9491348B2/example-4: camera lens, 9 elements, 53.398 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 53.398 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-36.469, 2.26, (1.592703, 35.4)),  # 1
    (30.379, 7.77, (1.72916, 54.7)),
    (-88.171, 0.1, None),
    (52.935, 2.86, (1.622625, 58.2)),
    (24.18, 8.79, (1.713, 53.9)),  # 5
    (-68.484, 1.71, None),
    (0.0, 2.49, None),  # 7: stop
    (113.936, 1.0, (1.496997, 81.6)),
    (21.897, 14.07, None),
    (33.938, 8.97, (1.8042, 46.5)),  # 10
    (-27.291, 3.11, (1.56732, 42.8)),
    (31.535, 5.86, None),
    (341.46, 8.0, (1.497103, 81.6)),
    (-18.19, 1.0, (1.806099, 33.3)),
    (-122.488, 14.0, None),  # 15
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -6.88428e-06, -6.17691e-09, 8.07853e-12, -1.97496e-14),
    13: (0.0, -5.80852e-06, 8.21675e-09, -5.73313e-11, -2.89049e-13),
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

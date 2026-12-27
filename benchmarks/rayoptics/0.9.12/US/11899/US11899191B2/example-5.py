"""US11899191B2/example-5: camera lens, 26 elements, 31.2 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 31.2 / 1.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (328.416, 8.46, (1.6727, 32.1)),  # 1
    (-307.585, 0.2, None),
    (-1228.688, 3.0, (1.883, 40.8)),
    (139.714, 23.57, None),
    (-104.74, 2.4, (1.883, 40.8)),  # 5
    (174.908, 4.78, (1.85478, 24.8)),
    (1279.113, 2.0, None),
    (543.94, 9.2, (1.6968, 55.5)),
    (-110.112, 0.3, None),
    (210.234, 2.5, (1.85478, 24.8)),  # 10
    (79.096, 12.99, (1.59522, 67.7)),
    (-233.372, 4.75, None),
    (84.201, 8.19, (1.76385, 48.5)),
    (540.356, 0.99, None),
    (335.498, 1.5, (1.76385, 48.5)),  # 15
    (45.199, 11.63, None),
    (251.321, 1.5, (1.53775, 74.7)),
    (31.422, 5.8, (1.85478, 24.8)),
    (81.658, 5.27, None),
    (-61.658, 1.5, (1.883, 40.8)),  # 20
    (-128.716, 16.17, None),
    (-99.969, 2.83, (1.89286, 20.4)),
    (-54.965, 1.5, (1.801, 35)),
    (173.675, 12.76, None),
    (0.0, 3.41, None),  # 25: stop
    (235.337, 4.61, (1.76385, 48.5)),
    (-113.674, 0.2, None),
    (54.577, 6.88, (1.816, 46.6)),
    (-788.583, 1.5, (1.7888, 28.4)),
    (75.05, 36.8, None),  # 30
    (-662.556, 1.5, (1.89286, 20.4)),
    (53.238, 8.93, (1.43875, 94.9)),
    (-115.345, 0.2, None),
    (128.222, 6.5, (1.90525, 35)),
    (-248.127, 0.2, None),  # 35
    (51.842, 10.18, (1.89286, 20.4)),
    (-83.149, 1.3, (1.79952, 42.2)),
    (-754.752, 2.01, None),
    (-742.792, 1.3, (1.85478, 24.8)),
    (23.0, 8.74, (1.816, 46.6)),  # 40
    (37.094, 3.06, None),
    (78.512, 7.08, (1.816, 46.6)),
    (-54.162, 1.3, (1.85478, 24.8)),
    (-246.393, 39.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, -9.99589e-07, -3.30011e-10, 2.67589e-13),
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

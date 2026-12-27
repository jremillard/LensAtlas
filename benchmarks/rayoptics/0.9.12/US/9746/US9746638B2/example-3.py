"""US9746638B2/example-3: camera lens, 14 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.66437, 0.167, (2.001, 29.13)),  # 1
    (2.55019, 0.006, None),
    (2.11546, 0.042, (1.43875, 94.94)),
    (0.28759, 0.232, None),
    (-82.15544, 0.066, (1.741, 52.64)),  # 5
    (-0.35545, 0.033, (1.89286, 20.36)),
    (-0.93329, 0.072, None),
    (-0.33083, 0.035, (1.85478, 24.8)),
    (3.14894, 0.065, (1.66672, 48.32)),
    (-0.48834, 0.025, None),  # 10
    (-1.45113, 0.05, (1.95375, 32.32)),
    (-0.46852, 0.003, None),
    (1.17858, 0.033, (1.95375, 32.32)),
    (15.91691, 0.003, None),
    (0.0, 0.082, None),  # 15: stop
    (26.48657, 0.033, (1.755, 52.32)),
    (0.44493, 0.032, None),
    (-42.62703, 0.033, (1.51633, 64.06)),
    (-9.34225, 0.469, None),
    (2.81287, 0.062, (1.95375, 32.32)),  # 20
    (-0.97311, 0.005, None),
    (1.12226, 0.033, (1.90366, 31.31)),
    (2.63299, 0.018, None),
    (-6.61629, 0.054, (1.95375, 32.32)),
    (-0.747, 0.033, (1.80518, 25.42)),  # 25
    (1.03374, 0.364, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (51533.294, 7.8635298e+00, 1.6321118e+01, -1.4441207e+03, 2.5589291e+04),
    19: (-2857.5398, 7.8214244e+00, -1.5802662e+01, -3.1108658e+00, 1.0379843e+03),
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

"""US8111471B2/table-5: miniature camera lens, 5 elements, 2.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.75 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.863, 0.248, (1.514, 58.1)),  # 1: stop
    (0.0, 0.3, (1.6492, 29.9)),
    (0.0, 0.05, (1.514, 58.1)),
    (1.834, 0.487, None),
    (-1.335, 0.469, (1.5264, 53.8)),  # 5
    (-1.294, 0.419, None),
    (1.846, 0.067, (1.54, 33)),
    (0.0, 0.3, (1.474, 56.4)),
    (0.0, 0.148, (1.514, 58.1)),
    (0.982, 0.265, None),  # 10
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.154509, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.58311, -5.4768e-02, -1.4172e-01, 1.4447e-01, -1.037e+00, 0.0, 0.0),
    4: (9.2173, 7.923e-02, 2.1572e-01, -1.1343e+00, 7.8484e+00, 0.0, 0.0),
    5: (0.85946, -5.1625e-01, -3.9987e-01, -3.0533e-01, 4.1271e+00, -3.7229e+01, 9.3731e+01),
    6: (1.2394, -4.8765e-01, 8.0583e-01, -9.5975e-01, 2.5339e-01, 1.1278e+00, 5.8523e-01),
    7: (-17.906, -5.5729e-01, 3.5754e-01, -1.0052e-02, -5.5453e-02, 1.3631e-02, 0.0),
    10: (-6.2139, -1.947e-01, 8.9227e-02, -4.9374e-02, 1.8147e-02, -2.627e-03, 0.0),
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

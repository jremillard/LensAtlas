"""US8004777B2/example-4: miniature camera lens, 4 elements, 4.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.478, 0.62, (1.5305, 55.7)),
    (-5.648, 0.05, None),
    (2.196, 0.35, (1.632, 23.4)),
    (1.285, 0.5, None),  # 5
    (-3.847, 0.53, (1.5305, 55.7)),
    (-2.023, 1.29, None),
    (2.379, 0.45, (1.5305, 55.7)),
    (1.298, 0.55, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.385498, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.519345, -9.95441e-03, -3.70079e-02, 3.18913e-02, -2.41371e-02, 0.0),
    3: (-14.982, -2.50549e-02, 2.1801e-02, -1.73279e-02, -5.35663e-03, 0.0),
    4: (-7.43881, -7.1149e-03, 2.54373e-02, 8.08177e-03, -6.87053e-03, 0.0),
    5: (-2.51309, 5.60764e-03, 2.43503e-02, 1.39954e-02, -8.39252e-03, 0.0),
    6: (-0.383212, 3.71992e-02, 4.50174e-02, 3.12756e-02, -2.43267e-02, 0.0),
    7: (-1.97948, 1.13576e-02, 2.44582e-02, 2.73189e-02, 5.77074e-03, -8.90552e-03),
    8: (-22.1858, -1.07862e-01, 3.37516e-02, -5.9066e-03, 6.70129e-04, -3.5435e-05),
    9: (-6.65018, -6.78815e-02, 1.60488e-02, -3.05089e-03, 3.11376e-04, -1.1992e-05),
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

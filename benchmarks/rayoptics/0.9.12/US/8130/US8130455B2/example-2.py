"""US8130455B2/example-2: miniature camera lens, 4 elements, 5.64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.64 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.175, 0.97, (1.5318, 56)),
    (122.649, 0.12, None),
    (6.34, 0.4, (1.583, 30)),
    (2.157, 1.21, None),  # 5
    (-26.733, 1.39, (1.5318, 56)),
    (-1.546, 0.48, None),
    (-9.606, 0.5, (1.5318, 56)),
    (1.896, 0.6, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.931334, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.43699, -3.5815e-04, 1.6135e-03, 1.5027e-03, 1.5586e-04, 0.0, 0.0),
    3: (30.0, 1.1786e-02, 1.7135e-02, 9.4718e-03, -2.6634e-03, 0.0, 0.0),
    4: (7.4875, -4.4145e-02, 2.9419e-02, -4.925e-03, 6.4643e-03, -4.4251e-03, 0.0),
    5: (-2.6561, -5.9955e-03, 1.737e-02, -6.0136e-03, 4.4566e-03, -1.7748e-03, 0.0),
    6: (-30.0, -6.7686e-03, 1.7809e-03, -1.6667e-04, 5.5864e-05, -2.1948e-05, 0.0),
    7: (-4.3289, -3.2933e-02, 1.0621e-02, -1.6646e-03, 3.1212e-04, -3.7925e-05, 0.0),
    8: (4.5872, -2.3064e-02, 7.5487e-03, -3.838e-04, -8.2178e-05, 1.2549e-05, -5.334e-07),
    9: (-9.1691, -2.2993e-02, 4.6131e-03, -6.3951e-04, 5.9737e-05, -2.7859e-06, 3.6304e-08),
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

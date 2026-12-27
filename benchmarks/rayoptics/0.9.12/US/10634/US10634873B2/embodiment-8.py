"""US10634873B2/embodiment-8: miniature camera lens, 4 elements, 1.82 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 1000.0
STOP = 3
EPD = 1.82 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.086, 0.547, (1.634, 20.4)),  # 1
    (1.313, 0.164, None),
    (0.0, 0.145, None),  # 3: stop
    (-2.887, 0.72, (1.617, 23.5)),
    (-0.908, 0.193, None),  # 5
    (-0.334, 0.313, (1.634, 20.4)),
    (-0.679, 0.03, None),
    (0.774, 0.782, (1.617, 23.5)),
    (2.881, 0.5, None),
    (0.0, 0.21, (1.508, 64.2)),  # 10
    (0.0, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1773, 2.0869e-01, 1.0093e-01, 1.9955e-01, 0.0, 0.0, 0.0),
    2: (4.2787, -9.8939e-02, -1.6956e-01, -4.9746e+00, 0.0, 0.0, 0.0),
    4: (14.436, -5.5609e-01, -1.1558e+00, -1.9035e-02, -5.522e+01, 0.0, 0.0),
    5: (-0.016411, -2.3617e-01, 1.5467e-01, -6.1069e+00, 2.7565e+01, -4.7288e+01, 2.9985e+01),
    6: (-2.0087, -1.8137e-01, -3.4733e+00, 1.4158e+01, -1.8049e+01, 9.0815e+00, -1.2211e+00),
    7: (-1.0909, 2.0326e-01, -9.9821e-01, 2.6426e+00, -2.92e+00, 1.2296e+00, 0.0),
    8: (-5.3036, 3.663e-02, -3.882e-02, -2.5734e-02, 3.706e-02, -1.3734e-02, 0.0),
    9: (-1.3323, -4.0908e-02, -2.404e-02, -4.7867e-02, 7.1935e-02, -3.5434e-02, 5.657e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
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

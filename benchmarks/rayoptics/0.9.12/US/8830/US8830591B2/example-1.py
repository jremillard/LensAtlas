"""US8830591B2/example-1: miniature camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 116.582
STOP = 1  # not given in the patent
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.5658, 0.2043, (1.53389, 56)),  # 1: stop
    (141.2691, 0.076, None),
    (0.6591, 0.4462, (1.63351, 23.6)),
    (3.8348, 0.2004, None),
    (-0.5581, 0.2327, (1.80518, 25.4)),  # 5
    (1.3129, 0.352, (1.7725, 49.6)),
    (-1.3129, 0.0338, None),
    (1.6504, 0.4158, (1.53389, 56)),
    (-0.9442, 1.576, None),
    (1.4487, 0.3906, (1.53389, 56)),  # 10
    (0.0, 0.0391, None),
    (0.0, 0.1367, (1.52, 63.4)),
    (0.0, 0.009148, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-9.2585, -8.4103e-02, 4.4508e+00, -9.023e+00, -2.2678e+00, 1.9176e+01, 1.4409e+01, -8.3711e+01, 7.5968e+01, -1.6197e+01, 7.8426e+00, -6.0387e+00, 3.1729e+00, -8.379e+00, 2.6881e+01, -7.289e+01, -2.8283e+00, -8.8073e+01, 2.3903e+02),
    2: (-2971901.0, 1.9432e-02, 1.1776e+01, -2.6878e+01, 6.4573e+00, 6.3919e+00, 1.2918e+02, -2.0234e+02, 3.2403e+02, -1.2725e+03, 1.1206e+03, 4.7628e+02, 5.0582e+02, -5.1252e+02, 1.6064e+03, -2.1433e+03, -1.5164e+02, -1.5495e+04, 1.1725e+04),
    3: (-0.14278, 4.9644e-02, 2.4117e+00, -1.3709e+01, 2.2952e+01, -1.3297e+00, -2.334e+01, 3.7625e+01, -1.4707e+02, 5.7815e+02, -8.6424e+02, 1.3059e+01, 1.6162e+03, 1.9553e+03, -2.2849e+04, 2.0585e+04, 3.4765e+04, 7.3863e+04, -1.8784e+05),
    4: (60.392, -2.5992e-02, -1.5504e+00, 2.0516e+01, -1.3218e+02, 2.7205e+02, 9.0129e+02, -6.1043e+03, 1.5729e+04, -2.425e+04, 1.0726e+04, 2.3339e+04, 1.7973e+04, -1.2236e+05, 4.1386e+05, -1.7781e+05, -4.579e+05, -4.0496e+06, 6.2426e+06),
    8: (-0.922904, -4.4217e-02, -1.9789e-01, 2.5528e+00, -1.2476e+01, 2.2419e+01, 1.114e+01, -7.523e+01, 2.9712e+01, 1.1328e+02, -9.4279e+01, -3.1389e+00, -1.0521e+01, -2.4805e+01, -1.9824e+01, 1.825e+02, 2.7805e+02, 1.2789e+02, -1.3434e+03),
    9: (0.6531, -4.5023e-02, 3.1598e-01, 1.3435e+00, -6.2372e+00, 1.1296e+01, 3.7351e+00, -2.6006e+01, -1.7964e+01, 1.1789e+02, -9.2284e+01, -9.5165e+00, 1.6864e+01, -1.8239e+00, 4.7057e+00, 5.0412e+01, 4.7616e+01, -1.5401e+02, 1.2313e+02),
    10: (-0.6757, 0.0, -9.8182e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

"""US9753248B2/example-3: camera lens, 5 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (261.0322, 0.8, (1.58913, 61.1)),  # 1
    (2.9871, 2.452, None),
    (7.9914, 4.08, (1.83481, 42.71)),
    (-6.1333, -0.1, None),
    (0.0, 1.7614, None),  # 5: stop
    (-3.2426, 0.75, (1.6336, 23.6)),
    (6.1442, 0.15, None),
    (4.4753, 1.7, (1.53158, 55.5)),
    (-4.7372, 0.22, None),
    (6.6076, 1.75, (1.53158, 55.5)),  # 10
    (0.0, 4.0, None),
    (0.0, 1.1, (1.5168, 64.2)),
    (0.0, 0.5312, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -1.1255624e-03, -1.1939386e-03, 1.2228935e-03, -3.2046067e-04, -1.8702067e-04, 6.1262604e-05, 2.5486955e-06, -5.0534565e-06),
    7: (-1.0, -1.3516087e-02, -2.2354906e-04, 1.615167e-04, -4.5632691e-04, 6.0493479e-04, -2.8669432e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.2603121e-02, 4.4795795e-03, -1.0765295e-04, -1.7425659e-04, -1.2410642e-04, 6.0352854e-06, 4.715884e-05, -1.4901146e-05),
    9: (-1.0, 0.0, -3.5844275e-04, 0.0, -8.6507181e-05, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -6.384835e-04, -3.7152329e-03, 1.1129135e-03, -6.4367111e-05, -2.662617e-04, 7.694595e-05, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

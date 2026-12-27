"""US11513316B2/example-1: camera lens, 10 elements, 18.016 mm, f/4.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 18.016 / 4.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.8217, 1.2462, (2.001, 29.1)),  # 1
    (19.4895, 0.2, None),
    (14.1644, 0.6, (1.58699, 59.5)),
    (7.3014, 3.0659, None),
    (0.0, 1.7441, None),  # 5: stop
    (-46.7326, 1.7853, (1.772, 50)),
    (-5.2409, 0.01, (1.56732, 42.8)),
    (-5.2409, 0.6, (1.75211, 25)),
    (-9.2988, 0.5181, None),
    (-6.1169, 0.75, (1.69895, 30)),  # 10
    (29.0408, 0.01, (1.56732, 42.8)),
    (29.0408, 2.2116, (2.001, 29.1)),
    (-14.0194, 2.1501, None),
    (-12.6251, 2.4265, (1.772, 50)),
    (-8.022, 1.3011, None),  # 15
    (-46.3085, 0.7, (1.80809, 22.8)),
    (0.0, 15.189015, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -6.99573e-05, 5.01968e-07, -1.32014e-07, 2.84445e-09, 0.0, 0.0),
    6: (0.0, 1.72235e-04, -4.97053e-06, 5.70084e-06, -2.3002e-06, 4.66915e-07, -3.59489e-08),
    14: (0.0, -1.157e-04, -6.73709e-07, 5.53616e-08, -3.201e-10, 0.0, 0.0),
    15: (-0.6087, -2.73845e-05, -8.655e-07, 2.45811e-08, -2.76025e-11, 7.17156e-12, -5.48961e-14),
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

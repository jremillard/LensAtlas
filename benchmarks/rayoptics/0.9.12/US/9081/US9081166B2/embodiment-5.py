"""US9081166B2/embodiment-5: camera lens, 9 elements, 1 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.5701, 0.0929, (1.7725, 49.6)),  # 1
    (1.1899, 0.0819, None),
    (0.532, 0.0242, (1.72825, 28.3)),
    (0.297, 0.1492, (1.55332, 71.7)),
    (0.9675, 0.0606, None),  # 5
    (0.0, 0.0242, None),  # 6: stop
    (1.454, 0.0145, (1.48749, 70.4)),
    (0.3517, 0.1685, None),
    (0.5641, 0.0457, (1.7725, 49.5)),
    (42.1636, 0.0303, None),  # 10
    (-1.722, 0.0145, (1.684, 31.3)),
    (0.5278, 0.0531, None),
    (0.4137, 0.0848, (1.48749, 70.4)),
    (0.6654, 0.0369, None),
    (0.8064, 0.0581, (2.001, 29.1)),  # 15
    (-1.5372, 0.1268, None),
    (-0.3589, 0.0145, (1.84666, 23.8)),
    (-0.9305, 0.171498, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.16534e+00, 5.62977e-01, 2.56569e+01, 0.0),
    9: (0.0, 5.13449e-01, 2.94646e+01, -3.48257e+02, 1.8606e+03),
    10: (0.0, 1.88801e+00, 0.0, 0.0, 0.0),
    12: (0.0, -3.46522e+00, 1.75023e+01, -3.3094e+02, 0.0),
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

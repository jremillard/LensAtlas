"""US7460310B2/example-5: camera lens, 7 elements, 7.31 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.31 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.895, 1.55, (1.883, 40.8)),  # 1
    (6.349, 1.9, None),
    (10.176, 2.0, (1.84666, 23.9)),
    (22.461, 18.36, None),
    (0.0, -0.5, None),  # 5: stop
    (5.18, 2.45, (1.8061, 40.9)),
    (-56.885, 0.18, None),
    (-44.837, 0.6, (1.72825, 28.5)),
    (4.208, 0.89, None),
    (11.309, 0.55, (1.90136, 31.6)),  # 10
    (7.419, 1.6, (1.63854, 55.4)),
    (-22.348, 7.13, None),
    (22.105, 1.75, (1.48749, 70.2)),
    (300.0, 3.59, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 15
    (0.0, 0.46877, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.03494, 2.12749e-04, 2.87627e-06, -5.79135e-08, 7.53642e-10),
    6: (-0.360747, -2.17817e-05, 1.52245e-06, 0.0, 0.0),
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

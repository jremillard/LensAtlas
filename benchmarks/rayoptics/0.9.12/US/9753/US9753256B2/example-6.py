"""US9753256B2/example-6: camera lens, 6 elements, 9.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.6851, 1.3, (1.5891, 61.1)),  # 1
    (5.1383, 1.73981, None),
    (16.029, 2.5, (1.5176, 63.5)),
    (-16.8086, 0.1, None),
    (6.403, 2.65, (1.883, 40.8)),  # 5
    (19.0103, 0.9879, None),
    (0.0, 0.30064, None),  # 7: stop
    (-61.1494, 0.70002, (1.9228, 18.9)),
    (5.4621, 0.91828, None),
    (-12.1786, 2.45658, (1.883, 40.8)),  # 10
    (-6.8772, 0.1, None),
    (8.2431, 2.30002, (1.618, 63.3)),
    (-100.0, 5.0, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.30544, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-1.0, -1.2122297e-03, 1.3696011e-03, -7.1383552e-04, 2.4890633e-04, -4.0674983e-05, -1.3564392e-05, 7.7003547e-06, -1.0465075e-06),
    4: (-1.0, -8.0487055e-04, 8.1164445e-04, -6.8390789e-04, 1.6003414e-04, -9.3041614e-06, -5.0412821e-06, 1.5575402e-06, -2.468452e-07),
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

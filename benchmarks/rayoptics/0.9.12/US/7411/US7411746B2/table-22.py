"""US7411746B2/table-22: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.807, 2.77, (1.76435, 50.1)),  # 1: stop
    (101.901, 0.58, None),
    (20.842, 1.1, (1.834, 42.8)),
    (8.442, 6.62, None),
    (50.37, 1.0, (1.71963, 54.5)),  # 5
    (7.968, 3.17, (1.74397, 31.2)),
    (-104.347, 3.32, None),
    (-16.22, 4.71, (1.76211, 27.3)),
    (-7.4, 1.0, (1.847, 25.2)),
    (46.49, 3.31, (1.61945, 63.7)),  # 10
    (-18.228, 0.2, None),
    (-343.57, 0.1, (1.52972, 42.7)),
    (-265.439, 3.44, (1.72882, 53.3)),
    (-14.962, 36.704686, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.4119e-05, 8.688e-08),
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

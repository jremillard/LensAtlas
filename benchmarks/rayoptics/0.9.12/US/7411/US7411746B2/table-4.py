"""US7411746B2/table-4: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.756, 2.8, (1.70469, 55.3)),  # 1: stop
    (157.205, 0.1, None),
    (24.898, 1.1, (1.83481, 42.7)),
    (9.6, 9.0, None),
    (39.478, 1.0, (1.713, 53.9)),  # 5
    (8.945, 3.31, (1.71918, 28.7)),
    (-131.43, 4.1, None),
    (-13.854, 2.79, (1.71192, 54.5)),
    (-8.792, 1.01, (1.80518, 25.4)),
    (0.0, 3.05, (1.60062, 62.4)),  # 10
    (-17.049, 0.27, None),
    (-136.3, 0.1, (1.52972, 42.7)),
    (-126.0, 2.68, (1.7725, 49.6)),
    (-15.494, 36.703786, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.7288e-05, -9.1638e-09),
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

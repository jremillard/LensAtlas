"""US7411746B2/table-13: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.909, 2.95, (1.71628, 53.3)),  # 1: stop
    (145.615, 0.1, None),
    (17.264, 1.1, (1.883, 40.8)),
    (8.178, 7.55, None),
    (72.599, 1.0, (1.69106, 54.3)),  # 5
    (8.991, 4.97, (1.7095, 29.3)),
    (-86.925, 3.65, None),
    (-19.764, 3.1, (1.70629, 40.6)),
    (-8.6, 1.16, (1.81072, 25.8)),
    (0.0, 2.92, (1.61693, 60)),  # 10
    (-13.576, 0.1, None),
    (-61.836, 0.1, (1.52972, 42.7)),
    (-111.342, 2.57, (1.77109, 49.8)),
    (-19.155, 36.686438, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -2.3835e-05, -8.7028e-08),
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

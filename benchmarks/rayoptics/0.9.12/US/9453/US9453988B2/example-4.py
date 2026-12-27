"""US9453988B2/example-4: camera lens, 6 elements, 4.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.9973, 0.9, (1.755, 52.3)),  # 1
    (3.7393, 2.79978, None),
    (8.3494, 3.80004, (1.83481, 42.7)),
    (-7.7315, 0.2, None),
    (0.0, 0.80018, None),  # 5: stop
    (-4.7516, 1.27018, (1.642, 22)),
    (166.8241, 2.0, (1.53391, 55.9)),
    (-3.8513, 0.22002, None),
    (8.073, 2.9412, (1.53391, 55.9)),
    (-4.5384, 1.10002, (1.642, 22)),  # 10
    (29.9978, 0.1, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.76917, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -3.8594121e-04, -4.3518574e-03, 3.1073592e-04, 6.9542519e-05, 7.293933e-06, 3.7845918e-05, 1.9301682e-05, -1.2575834e-05),
    7: (-4.1504, -1.3887809e-02, -8.8411041e-03, 5.3214188e-05, -4.2423141e-04, 1.2052383e-03, 5.1109027e-04, -3.0708602e-04, 2.7449176e-05),
    8: (0.0, 0.0, 1.5011525e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, -2.0232873e-03, 1.3362412e-03, -2.8778408e-03, 1.5063517e-03, -3.7590158e-04, 5.0019241e-05, 0.0, 0.0),
    10: (-1.0, -1.9079291e-02, 3.4003563e-02, -1.8357425e-02, 6.1921395e-03, -1.3201558e-03, 6.2702021e-05, 0.0, 0.0),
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

"""US8508855B2/table-7: camera lens, 6 elements, 1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 71.968
STOP = 1  # not given in the patent
EPD = 1 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.395, 0.086, (1.5101, 56.2)),  # 1: stop
    (0.692, 0.061, None),
    (0.719, 0.215, (1.7725, 49.6)),
    (-1.586, 0.014, None),
    (0.393, 0.235, (1.6935, 53.2)),  # 5
    (1.255, 0.097, None),
    (-1.02, 0.054, (1.8467, 23.8)),
    (0.704, 0.046, None),
    (3.212, 0.158, (1.713, 53.9)),
    (-0.751, 0.108, None),  # 10
    (0.0, 0.806, (1.5163, 64.1)),
    (0.0, 0.072, None),
    (1.176, 0.18, (1.8061, 40.9)),
    (0.0, 0.062, None),
    (0.0, 0.108, (1.5163, 64.1)),  # 15
    (0.0, 0.004043, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    1: (0.0, 4.06983e+00, 1.62605e+01, -7.52623e+01, 1.582e+02, 9.38801e+01, -1.57833e+03, 3.12054e+03),
    2: (0.0, -3.96289e+00, 1.39482e+01, 1.30803e+01, -6.85039e+01, -8.43208e+01, -2.99084e+01, 8.15941e+02),
    5: (0.0, -2.411e+00, 0.0, 2.57974e+00, 0.0, 5.16956e+01, 0.0, -6.40602e+02),
    6: (0.0, 2.23771e+00, 0.0, 2.21007e+00, 0.0, 1.24166e+02, 0.0, 5.80033e+02),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

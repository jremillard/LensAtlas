"""US12817152B2/example-9: camera lens, 8 elements, 33.589 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 33.589 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (109.44362, 0.753, (1.68948, 31.02)),  # 1
    (16.59289, 0.2, None),
    (18.52521, 1.798, (1.9165, 31.6)),
    (53.86647, 1.25, None),
    (0.0, 6.14, None),  # 5: stop
    (19.0797, 4.0, (1.883, 39.22)),
    (-33.62189, 1.145, (1.69895, 30.13)),
    (25.52515, 3.248, None),
    (-10.66303, 1.5, (1.80301, 25.53)),
    (-15.71497, 1.56, None),  # 10
    (120.06667, 5.089, (1.77535, 50.3)),
    (-26.6603, 14.044, None),
    (-22.96384, 1.2, (1.85025, 30.05)),
    (-86.09314, 0.1, None),
    (156.16975, 4.124, (1.883, 39.22)),  # 15
    (-218.6842, 6.761, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -3.4772634e-05, 1.2858645e-06, -2.2859478e-08, 1.6870353e-10, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -4.2113873e-05, 2.0500981e-06, -4.8021533e-08, 4.6913708e-10, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 5.2002728e-04, 3.7715522e-07, -3.2519041e-08, 3.9321407e-10, -2.8514724e-12, 3.4925368e-14, -2.0310519e-16, -9.9244973e-22),
    10: (0.0, 4.2869338e-04, -4.9785719e-08, -1.2961676e-08, -1.6062831e-11, 1.2489769e-12, 4.8441739e-15, -1.5434907e-16, 5.6899341e-19),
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

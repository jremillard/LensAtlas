"""US5900987A/table-2: projection lens, 11 elements, 65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 65 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    3: (0.0, -1.8472e-06, 1.7951e-09, 3.8227e-12, -6.4936e-15, -1.6112e-19, -2.0328e-21),
    4: (-6.0, -3.0348e-09, 1.2372e-08, -2.6347e-12, 1.2805e-14, -4.2741e-18, -7.2023e-20),
    5: (0.0, 5.5142e-06, 2.3098e-08, -7.8388e-11, 4.4028e-13, -1.107e-15, 1.1697e-18),
    16: (0.0, 1.5173e-06, 1.487e-09, -1.2077e-11, 5.8468e-14, -1.2585e-16, 9.5929e-20),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.2623, 12.2, (1.607385, 56.713892)),  # 1
    (-151.0216, 0.85, None),
    (72.4851, 6.78, (1.491756, 57.44)),
    (78.8335, 5.97, None),
    (171.1424, 5.0, (1.491756, 57.44)),  # 5
    (91.0328, 7.0, None),
    (-38.034, 2.64, (1.806105, 40.734353)),
    (38.034, 1.7, None),
    (47.8102, 5.0, (1.846663, 23.784819)),
    (293.4792, 39.546, None),  # 10
    (0.0, 2.0, None),  # 11: stop
    (-124.3987, 2.7, (1.784715, 25.704276)),
    (-197.7516, 4.7, (1.487489, 70.441164)),
    (-53.0339, 0.2, None),
    (41.2885, 4.22, (1.491756, 57.44)),  # 15
    (49.1002, 40.32, None),
    (0.0, 25.27, None),
    (1596.4179, 3.5, (1.846663, 23.784819)),
    (132.5951, 12.22, (1.487489, 70.441164)),
    (-84.0672, 0.2, None),  # 20
    (134.8605, 7.42, (1.696802, 55.459694)),
    (-302.4425, 23.024, None),
    (0.0, 102.5, (1.516798, 64.198258)),
    (0.0, 0.2, None),
    (0.0, 3.0, (1.508471, 61.266087)),  # 25
    (0.0, 9.999, None),
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

"""US7626766B2/embodiment-10: zoom lens, 11 elements, 5.29 to 50.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d26; F/4 is assumed, no result depends on it
    1: (5.29, 4.0, 0.7, 16.2702, 4.8584, 5.3124, 0.871174),
    2: (17.24, 4.0, 9.8346, 6.0545, 7.5841, 12.8018, 0.834129),
    3: (50.82, 4.0, 17.3397, 0.9, 18.8861, 6.6549, 0.898665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.4789e-04, 2.2706e-07, -2.5419e-08, 5.558e-09),
    18: (0.0, -4.6981e-04, 9.0647e-07, -1.4773e-06, 7.5355e-08),
    21: (0.12112, -6.6715e-05, 1.6658e-06, -1.3639e-07, 3.2548e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.114, 0.9, (1.84666, 23.78)),  # 1
        (21.591, 3.7, (1.48749, 70.45)),
        (0.0, 0.15, None),
        (24.457, 2.7, (1.7725, 49.65)),
        (109.77, d5, None),  # 5
        (109.77, 0.63, (1.83481, 42.72)),
        (6.258, 4.0645, None),
        (0.0, 4.4, (1.7725, 49.65)),
        (0.0, 4.4, (1.7725, 49.65)),
        (0.0, 0.3275, None),  # 10
        (-20.562, 0.72, (1.60602, 57.44)),
        (13.123, 0.3126, None),
        (22.973, 1.5, (1.84666, 23.78)),
        (-39.342, d14, None),  # 14: stop
        (0.0, 0.9, None),  # 15
        (8.045, 1.94, (1.8061, 40.73)),
        (117.856, 1.8917, None),
        (10.924, 2.0, (1.66547, 55.18)),
        (-9.488, 0.58, (1.80518, 25.46)),
        (6.05, d20, None),  # 20
        (11.207, 1.6, (1.51835, 70.33)),
        (36.946, d22, None),
        (10.854, 2.0, (1.48749, 70.45)),
        (-37.672, 2.265, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

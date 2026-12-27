"""US11789246B2/table-1: zoom lens, 11 elements, 9.38 to 24.48 mm, f/1.86 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d20, d24
    1: (9.38, 1.86, 33.914, 5.468, 2.72, 7.218, 5.249, 1.142386),
    2: (15.16, 2.33, 17.462, 0.952, 6.227, 10.816, 5.311, 1.143082),
    3: (24.48, 2.9, 4.411, 0.952, 12.032, 15.831, 4.783, 1.142766),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.92, 1.335e-05, 8.097e-09, 5.896e-11, 2.535e-14),
    4: (0.0, 1.121e-05, 1.506e-08, -5.526e-11, 1.418e-13),
    8: (-2.684, 3.167e-05, -4.932e-08, 0.0, 0.0),
    9: (0.0, 1.468e-05, -1.809e-08, 0.0, 0.0),
    15: (0.0, -9.348e-06, -3.608e-08, -7.025e-10, -7.408e-12),
    17: (0.0, 2.161e-05, 5.468e-08, -1.462e-09, 1.043e-11),
}  # fmt: skip


def rows(d6, d7, d15, d17, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (96.674, 1.904, (1.6935, 53.2)),  # 1
        (13.289, 12.865, None),
        (-47.357, 1.36, (1.5135, 63.6)),
        (53.421, 0.324, None),
        (33.783, 3.264, (2.0007, 25.5)),  # 5
        (104.441, d6, None),
        (0.0, d7, None),  # 7: stop
        (19.091, 4.352, (1.7433, 49.3)),
        (-91.087, 1.708, None),
        (26.607, 2.856, (1.5932, 67.9)),  # 10
        (-194.792, 0.952, (1.738, 32.3)),
        (12.643, 4.77, None),
        (28.917, 0.952, (1.7283, 28.4)),
        (18.811, 4.488, (1.4971, 81.5)),
        (-21.776, d15, None),  # 15
        (123.288, 1.088, (1.6935, 53.2)),
        (25.904, d17, None),
        (43.481, 4.76, (1.804, 46.6)),
        (-68.266, 1.088, (1.7283, 28.4)),
        (-101.267, d20, None),  # 20
        (0.0, 0.9, (1.5168, 63.9)),
        (0.0, 1.5, None),
        (0.0, 1.0, (1.5168, 63.9)),
        (0.0, d24, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

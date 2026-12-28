"""US8154801B2/embodiment-4: zoom lens, 11 elements, 1 to 4.5 mm, f/3.5 to 3.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d13, d16, d26
    1: (1.0, 3.5, 0.143, 1.955, 0.826, 0.239, 0.128622),
    2: (2.124, 3.609, 1.151, 0.948, 0.554, 0.501, 0.132672),
    3: (4.5, 3.812, 1.876, 0.222, 0.317, 0.748, 0.125976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -1.60838e-02, 4.03442e-02, 1.96911e-02, 7.81497e-02),
    13: (0.0, 4.69514e-02, 3.43842e-02, 1.96911e-02, -1.46431e-02),
    16: (0.0, 4.5066e-02, 8.55803e-03, -1.96911e-02, 6.06103e-02),
    19: (0.0, -2.32031e-02, 9.923e-03, 1.96911e-02, -2.45483e-02),
}  # fmt: skip


def rows(d5, d10, d13, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (12.22554, 0.158735, (1.94595, 18)),  # 1
        (4.80954, 0.35169, (1.6968, 55.5)),
        (-35.31917, 0.02381, None),
        (3.10784, 0.276445, (1.883, 40.8)),
        (9.0305, d5, None),  # 5
        (75.93258, 0.095241, (1.90366, 31.3)),
        (1.2637, 0.229365, None),
        (-1.86544, 0.095853, (1.83481, 42.7)),
        (1.6072, 0.230113, (1.94595, 18)),
        (0.0, d10, None),  # 10
        (0.0, 0.238102, None),  # 11: stop
        (1.70215, 0.285722, (1.5247, 56.2)),
        (-5.22154, d13, None),
        (2.08834, 0.095629, (1.92286, 20.9)),
        (1.22931, 0.29949, (1.76802, 49.2)),  # 15
        (-3.56426, d16, None),
        (-15.28778, 0.159054, (1.58228, 29.5)),
        (1.01962, 0.896031, None),
        (2.66535, 0.348081, (1.5247, 56.2)),
        (-2.97199, 0.238653, None),  # 20
        (0.0, 0.068256, (1.5168, 64.2)),
        (0.0, 0.238102, None),
        (0.0, 0.120638, (1.55232, 63.4)),
        (0.0, 0.111114, None),
        (0.0, 0.079367, (1.5168, 64.2)),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

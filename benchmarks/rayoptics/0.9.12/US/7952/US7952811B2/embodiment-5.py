"""US7952811B2/embodiment-5: zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.58 to 6.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.58, 17.2, 4.025, 1.899),
    2: (8.01, 3.61, 5.726, 8.809, 2.256),
    3: (17.47, 6.05, 0.8, 20.425, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.28063e-04, -1.1482e-05, 6.32923e-08, -9.1169e-11),
    2: (0.0, -3.01495e-04, 5.97981e-05, -1.6244e-06, 2.67502e-09),
    3: (0.0, -8.24673e-04, 3.98809e-05, -1.06367e-06, 1.07889e-08),
    4: (0.0, -5.61184e-04, 2.16383e-05, -7.25878e-07, 8.31486e-09),
    6: (0.0, -1.42483e-03, -6.67654e-05, -3.5572e-06, -2.45838e-07),
    7: (0.0, 3.48198e-05, -7.4332e-05, -2.08918e-06, -1.23087e-07),
    11: (0.0, 7.08e-04, -7.21864e-05, 4.52026e-06, -1.08313e-07),
    12: (0.0, 1.71107e-03, -1.20107e-04, 6.25978e-06, -1.34675e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-37.751, 1.085, (1.85135, 40.1)),  # 1
        (6.552, 2.156, None),
        (10.316, 2.037, (2.00178, 19.3)),
        (20.713, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (6.007, 2.0, (1.62263, 58.16)),
        (-12.637, 0.15, None),
        (12.19, 1.477, (1.83481, 47.2)),
        (-6.072, 0.4, (1.68893, 31.2)),
        (3.722, d10, None),  # 10
        (33.877, 1.85, (1.61881, 63.9)),
        (-12.155, d12, None),
        (0.0, 0.3, (1.51872, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.51872, 64.2)),  # 15
        (0.0, 0.6, None),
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

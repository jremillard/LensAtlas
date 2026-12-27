"""US11789246B2/table-11: zoom lens, 10 elements, 9.38 to 24.48 mm, f/1.86 to 2.94. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d19, d21
    1: (9.38, 1.86, 33.01, 6.657, 2.696, 7.976, 6.827, 1.991198),
    2: (15.16, 2.38, 18.064, 0.798, 6.57, 11.448, 6.827, 1.989752),
    3: (24.48, 2.94, 4.518, 1.217, 12.337, 16.533, 7.124, 1.988543),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.929, 1.658e-05, 2.222e-08, 3.902e-11, -4.443e-14),
    4: (0.0, 1.081e-05, 6.893e-09, 3.858e-11, -2.974e-14),
    8: (-0.195, -4.971e-06, 1.821e-08, 0.0, 0.0),
    9: (0.0, 1.321e-05, 9.53e-09, 0.0, 0.0),
    15: (0.0, 1.19e-05, 5.55e-08, -4.859e-10, 2.837e-12),
    16: (0.0, 9.045e-06, 2.238e-07, 0.0, 0.0),
    17: (0.0, 1.927e-05, 2.308e-07, -5.111e-10, 4.618e-12),
    18: (0.0, -4.452e-06, 1.587e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.239, 1.88, (1.6935, 53.2)),  # 1
        (12.699, 12.475, None),
        (-54.916, 1.389, (1.5891, 61.1)),
        (59.14, 0.358, None),
        (32.753, 3.4, (2.0007, 25.5)),  # 5
        (102.675, d6, None),
        (0.0, d7, None),  # 7: stop
        (20.263, 4.216, (1.7433, 49.3)),
        (-176.689, 2.733, None),
        (29.309, 3.264, (1.5932, 67.9)),  # 10
        (-58.729, 0.952, (1.738, 32.3)),
        (15.058, 3.672, None),
        (25.588, 0.952, (1.7283, 28.4)),
        (19.04, 4.216, (1.4971, 81.5)),
        (-24.342, d15, None),  # 15
        (-192.356, 1.174, (1.7433, 49.3)),
        (45.297, d17, None),
        (33.938, 3.689, (1.7738, 47.2)),
        (-310.68, d19, None),
        (0.0, 2.888, (1.5168, 63.8)),  # 20
        (0.0, d21, None),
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

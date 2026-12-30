"""Compact zoom lens, 3 elements, f = 100 to 250 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (174.1, 41.68, 22.44),
    2: (61.24, 68.01, 108.98),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    1: (0.0, 1.1404e-05, -1.3366e-08, 1.5165e-10, -1.3646e-12, 0.0, 0.0),
    2: (0.0, -3.3916e-07, 2.8369e-07, 0.0, -3.4694e-13, 0.0, 0.0),
    4: (0.0, 0.0, -2.3561e-07, 0.0, -5.019e-14, 0.0, 1.8067e-18),
    5: (0.0, 0.0, 3.6531e-08, 0.0, 2.1973e-14, 0.0, 0.0),
    6: (0.0, -6.3592e-06, -5.0629e-07, -1.2806e-10, 0.0, 0.0, 0.0),
    7: (0.0, -2.727e-05, -1.1239e-07, -1.5389e-10, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-688.53, 26.29, 1.51),  # 1
        (80.63, d2, None),
        (0.0, -0.96, None),
        (102.27, 81.12, 1.51),
        (-112.27, d5, None),  # 5
        (166.5, 33.03, 1.51),
        (70.49, d7, None),
        (0.0, 12.83, 1.51),
        (0.0, 78.179, None),  # 9
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))

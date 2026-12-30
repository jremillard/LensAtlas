"""Zoom lens, 7 elements, 4.49946 to 12.89906 mm, f/2.5943 to 4.5554. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.63777, 2.53628, 0.92173),
    2: (3.67812, 6.49668, 1.85245),
    3: (1.5, 12.98144, 0.99588),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0011025, 3.8561e-05, -4.3968e-06),
    8: (0.0, 0.0018035, -0.00023483, 1.2407e-05),
    9: (0.0, 0.00099312, -0.00019052, 3.477e-06),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (64.2184, 0.7, 1.8061),  # 1
        (4.6497, 2.0, None),
        (8.3957, 1.8, 1.84666),
        (19.5987, d4, None),
        (0.0, 1.2, None),  # 5
        (132.5487, 0.7, 1.6968),
        (9.3894, 2.0, 1.618),
        (-7.9922, 0.15, None),
        (3.4987, 1.8, 1.7432),
        (6.9089, 0.7, 1.84666),  # 10
        (2.5638, d11, None),
        (18.7489, 1.8, 1.58913),
        (-19.7491, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2099, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

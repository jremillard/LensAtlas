"""Zoom lens, 7 elements, 4.85 to 14 mm, f/2.84 to 5.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (12.514, 3.77, 1.361, 1.000999),
    2: (4.847, 9.385, 1.161, 1.00328),
    3: (1.91, 14.681, 1.361, 1.005968),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.68, 9.29638e-05, -3.43351e-06, 3.76793e-07, -1.12877e-08),
    6: (-1.945, -6.63486e-05, -1.90989e-05, 4.36486e-06, -4.84865e-07),
    12: (-3.7, -1.25945e-05, -9.45222e-06, -3.95032e-07, 4.69346e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (133.073, 1.5, 1.80432),  # 1
        (5.265, 2.5, None),
        (9.175, 2.05, 1.92286),
        (17.23, d4, None),
        (0.0, 0.6, None),  # 5
        (7.947, 1.8, 1.5145),
        (-16.294, 0.2, None),
        (5.516, 2.25, 1.7859),
        (-8.243, 0.8, 1.72825),
        (3.049, d10, None),  # 10
        (24.708, 2.5, 1.58323),
        (-9.297, d12, None),
        (0.0, 1.7, 1.5168),
        (0.0, d14, None),  # 14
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

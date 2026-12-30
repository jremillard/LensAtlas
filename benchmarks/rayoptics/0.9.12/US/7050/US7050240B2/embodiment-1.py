"""Zoom lens, 8 elements, 2.29 to 5.75 mm, f/0.99 to 1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.11  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (13.49, 5.99, 1.0, 3.054437),
    2: (1.97, 1.29, 5.7, 3.057799),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-1.115866, 7.97e-05, 0.00019, -7.93e-05, 9.81e-06, 7.78e-07, -1.65e-07, -1.83e-08, 2.37e-09),
    10: (-45.7790888, 9.44e-05, 0.000376, -0.000111, 1.94e-05, 1.04e-06, -5e-07, 9.72e-09, 2.27e-09),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (53.7091, 0.78, 1.834),  # 1
        (7.0789, 0.89, None),
        (9.7206, 0.7, 1.51633),
        (6.282, 3.34, None),
        (-17.077, 0.7, 1.6727),  # 5
        (8.5937, 3.04, 1.92286),
        (0.0, d7, None),
        (0.0, d8, None),
        (10.1803, 4.0, 1.58913),
        (-34.3402, 0.17, None),  # 10
        (15.1654, 3.41, 1.497),
        (-25.1742, 0.1, None),
        (29.0623, 0.7, 1.92286),
        (7.5144, 0.63, None),
        (11.3523, 3.51, 1.72916),  # 15
        (-17.9806, d16, None),
        (0.0, 3.0, 1.51633),
        (0.0, d18, None),  # 18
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
print(json.dumps(out))

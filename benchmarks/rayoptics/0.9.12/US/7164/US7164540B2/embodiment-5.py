"""Zoom lens, 9 elements, 28.50 to 138.00 mm, f/5.3 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.8, 3.3, 11.75, 8.288348),
    2: (9.99, 3.0, 3.44, 39.698884),
    3: (15.8, 0.3, 3.48, 65.758844),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.3464e-05, 4.2469e-07, -5.041e-09),
    10: (0.0, 0.00015477, 9.8126e-07, -1.0973e-08),
    13: (0.0, 6.2569e-05, 9.761e-07, 8.106e-09),
    14: (0.0, -1.9172e-05, 1.2386e-06, 6.0275e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-32.696, 1.1, 1.84666),  # 1
        (-56.953, 0.1, None),
        (36.288, 2.9, 1.58913),
        (-57.074, d4, None),
        (-16.922, 1.0, 1.804),  # 5
        (10.343, 2.98, 1.78472),
        (40.454, d7, None),
        (10.875, 1.0, 1.84666),
        (7.647, 3.7, 1.58913),
        (-101.328, 0.2, None),  # 10
        (51.984, 2.36, 1.51633),
        (-21.403, d12, None),
        (-96.239, 2.71, 1.60585),
        (-22.327, 3.22, None),
        (-9.69, 1.3, 1.72916),  # 15
        (8650.45, d16, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

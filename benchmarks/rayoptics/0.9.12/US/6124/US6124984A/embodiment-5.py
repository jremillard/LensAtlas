"""Zoom lens, 10 elements, 1 to 2.84957 mm, f/2.729 to 4.049. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d15, d19
    1: (3.98366, 0.35397, 0.389),
    2: (1.76458, 1.30802, 0.389),
    3: (0.67254, 2.64587, 0.389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (99.0, 0.0849548, 0.0143943, -0.00244002, 0.0925524),
}  # fmt: skip


def rows(d5, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (4.88942, 0.1947, 1.8061),  # 1
        (1.5708, 0.5133, None),
        (-7.3822, 0.177, 1.5168),
        (1.5361, 0.4602, 1.84666),
        (4.0004, d5, None),  # 5
        (0.0, 0.1416, None),
        (5.7721, 0.2832, 1.835),
        (-12.0993, 0.0177, None),
        (1.9667, 0.9912, 1.67003),
        (-2.5205, 0.9735, 1.84666),  # 10
        (1.5044, 0.2655, None),
        (15.9309, 0.2832, 1.72342),
        (-6.5485, 0.0885, None),
        (2.0489, 0.354, 1.702),
        (15.5822, d15, None),  # 15
        (13.5012, 0.2655, 1.6935),
        (-8.1275, 0.177, None),
        (0.0, 0.5841, 1.5168),
        (0.0, d19, None),  # 19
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

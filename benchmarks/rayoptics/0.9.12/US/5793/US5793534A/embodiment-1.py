"""Zoom lens, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (6.9158, 6.4594, 6.477),
    2: (1.0, 1.1, 31.065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-50.6333532015, 0.0003146318551797, -5.967783187191e-06, 1.260235154036e-07, -1.304992173681e-09),
    15: (0.0, 1.29862813154e-05, -1.756483082906e-07, 1.366696885687e-09, -8.671899517115e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.734),  # 1
        (21.471, 3.6, None),
        (44.36, 4.31, 1.84666),
        (-177.735, d4, None),
        (0.0, 1.24, None),  # 5
        (19.399, 6.74, 1.56907),
        (-10.661, 0.8, 1.81474),
        (29.196, 0.71, None),
        (-43.933, 1.16, 1.7995),
        (-98.728, 0.3, None),  # 10
        (-39.354, 1.75, 1.757),
        (-15.907, 0.1, None),
        (66.193, 1.0, 1.84666),
        (23.204, 7.88, 1.744),
        (-15.849, d15, None),  # 15
        (-41.877, 2.5, 1.84666),
        (-20.67, 0.1, None),
        (-48.546, 1.5, 1.835),
        (52.874, 6.57, None),
        (-11.942, 1.5, 1.7725),  # 20
        (-34.501, d21, None),  # 21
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
print(json.dumps(out))

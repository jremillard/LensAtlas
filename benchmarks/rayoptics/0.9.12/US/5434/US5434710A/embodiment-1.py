"""Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17
    1: (42.52, 7.74, 38.852478),
    2: (16.83, 5.85, 54.695412),
    3: (2.0, 3.9, 80.810985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -3.7466e-05, -8.2306e-08, 5.0944e-10, -5.1942e-12),
}  # fmt: skip


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (59.667, 2.07, 1.72916),  # 1
        (27.088, 8.05, None),
        (148.822, 1.55, 1.734),
        (32.842, 4.56, None),
        (30.12, 4.14, 1.78472),  # 5
        (49.266, d6, None),
        (22.035, 3.83, 1.5725),
        (-2974.406, 0.1, None),
        (35.604, 2.21, 1.63854),
        (97.166, 1.24, None),  # 10
        (-61.647, 1.0, 1.78472),
        (60.047, d12, None),
        (0.0, 1.0, None),
        (32.774, 4.77, 1.65844),
        (-42.286, 2.87, None),  # 15
        (-98.504, 2.48, 1.757),
        (38.557, d17, None),  # 17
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

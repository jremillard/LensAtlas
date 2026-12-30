"""Zoom lens, 11 elements, 29.005 to 58.21 mm, f/2.9 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (1.0924, 9.4057, 5.999),
    2: (7.2598, 1.1853, 34.711),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (192.4417395, 0.0001405736527, 5.934741859e-07, 2.529970914e-09, 2.221682217e-11),
    18: (-24.04648559, -4.05395384e-06, -3.404100952e-08, 2.900082058e-10, -1.968864011e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-18.208, 1.59, 1.80518),  # 1
        (-26.649, 0.1, None),
        (-78.298, 2.2, 1.497),
        (-19.381, d4, None),
        (0.0, 2.64, None),  # 5
        (-21.393, 0.8, 1.6228),
        (8.172, 3.92, 1.81474),
        (-155.362, 0.73, None),
        (-30.231, 1.67, 1.72342),
        (71.756, 0.11, None),  # 10
        (52.15, 2.28, 1.618),
        (-17.33, 0.12, None),
        (-85.509, 5.23, 1.497),
        (-8.449, 1.2, 1.84666),
        (-12.157, d15, None),  # 15
        (-45.641, 1.85, 1.84666),
        (-26.07, 0.12, None),
        (-153.453, 1.2, 1.62299),
        (34.213, 6.59, None),
        (-15.305, 1.2, 1.6968),  # 20
        (-61.071, d21, None),  # 21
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

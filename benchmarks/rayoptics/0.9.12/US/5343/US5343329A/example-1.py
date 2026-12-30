"""Zoom lens, 8 elements, 29 to 77.39 mm, f/3.6 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (3.9, 11.44, 8.1),
    2: (7.27, 5.53, 27.6),
    3: (10.48, 2.47, 51.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.1014234e-06, 1.8285133e-09, -7.7801825e-12),
    10: (0.0, 5.5216448e-05, 3.6450519e-07, -9.2039024e-10),
    11: (0.0, 5.022295e-05, 2.0250687e-07, 5.3626768e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-42.988, 1.5, 1.834),  # 1
        (90.498, 2.88, None),
        (52.111, 4.0, 1.6968),
        (-29.362, d4, None),
        (-16.814, 1.5, 1.73077),  # 5
        (27.555, 2.67, 1.80518),
        (-74.154, 3.56, None),
        (15.613, 2.3, 1.80518),
        (9.481, 6.44, 1.58913),
        (-20.364, d10, None),  # 10
        (-25.577, 3.4, 1.68893),
        (-15.02, 2.7, None),
        (-10.02, 1.4, 1.7725),
        (-125.86, d14, None),  # 14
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

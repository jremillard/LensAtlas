"""Zoom lens, 5 elements, 26.2 to 38.7 mm, f/6.6 to 9.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (7.42, 7.392294),
    2: (4.84, 13.936074),
    3: (2.7, 21.953327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.5037e-12, -0.00026238, 3.4544e-06, 7.6603e-09, -8.0922e-10),
    4: (-24.505, -2.2812e-05, 2.2459e-05, -4.825e-07, 1.0829e-08),
    7: (2.1139e-12, -0.00011103, 2.0763e-05, -3.1092e-07, 4.1011e-09),
    8: (262.89, -0.00025268, 1.122e-05, -1.1891e-07, 2.442e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-732.167, 2.2, 1.525),  # 1
        (-15.761, 0.7, None),
        (-12.896, 1.3, 1.583),
        (-41.519, 2.2, None),
        (-44.449, 2.9, 1.51633),  # 5
        (-8.028, d6, None),
        (751.029, 1.5, 1.497),
        (100.0, 4.2, None),
        (-6.9, 1.5, 1.497),
        (-18.0, d10, None),  # 10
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

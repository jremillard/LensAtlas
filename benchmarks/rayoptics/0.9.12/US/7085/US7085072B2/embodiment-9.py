"""Zoom lens, 6 elements, 3.333 to 6.0963 mm, f/2.7978 to 3.8098. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d7, d11, d17
    1: (0.85, 5.68455, 2.66687, 0.5),
    2: (1.85271, 2.37694, 4.97177, 0.5),
    3: (0.85, 0.85, 7.50142, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00051925, -8.6387e-06, 1.9647e-07, -1.1057e-09),
    4: (0.0, 0.0013671, 8.1771e-05, -3.6217e-06, 0.0),
    7: (0.0, 0.00043065, 2.6013e-05, -2.0824e-06, 0.0),
    9: (0.0, -0.00041184, 1.1206e-05, -4.1289e-07, 0.0),
    11: (0.0, 0.0021294, 8.6703e-05, 1.0081e-05, 0.0),
    13: (0.0, -0.00062678, -3.8823e-05, 1.137e-06, 0.0),
}  # fmt: skip


def rows(d3, d7, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-9.24, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, d3, None),
        (-6.42, 0.7, 1.5481),
        (4.88, 0.66, None),  # 5
        (6.35, 3.46, 1.7552),
        (-197.62, d7, None),
        (0.0, 0.0, None),
        (4.66, 5.5, 1.6204),
        (-3.8, 0.7, 1.7552),  # 10
        (-28.86, d11, None),
        (14.14, 2.31, 1.4875),
        (-18.38, 1.72, None),
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),  # 15
        (0.0, 0.6, 1.5163),
        (0.0, d17, None),  # 17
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

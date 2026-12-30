"""Zoom lens, 9 elements, 38.9 to 131 mm, f/4.54 to 11.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (1.7, 4.77702, 5.62694, 7.130433),
    2: (8.10722, 4.29345, 2.00553, 23.328753),
    3: (12.29582, 0.7, 0.95, 55.79084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.5635e-06, 8.0737e-08, -2.7849e-09, 4.147e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    12: (0.0, 9.7423e-05, -6.7565e-08, 7.1568e-09, -7.8485e-11),
    13: (0.0, 0.00018346, 3.8923e-07, 7.6107e-09, -8.7159e-11),
    17: (0.0, 2.9258e-05, 4.9354e-07, -2.8024e-09, 3.863e-11),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (12.3955, 2.0, 1.497),  # 1
        (149.3462, 0.1, None),
        (-184.3987, 1.0, 1.788),
        (48.1818, d4, None),
        (39.7315, 1.35, 1.61772),  # 5
        (-19.8503, 0.1, None),
        (-19.4178, 0.8888, 1.788),
        (-107.9985, 0.9242, None),
        (0.0, d9, None),
        (64.0102, 0.777, 1.8044),  # 10
        (11.5871, 5.029, 1.57135),
        (-15.0152, d12, None),
        (-10.0699, 0.75, 1.6968),
        (-59.1291, 0.1, None),
        (-59.1293, 3.7, 1.84666),  # 15
        (-20.867, 1.577, None),
        (-12.6393, 1.1, 1.7725),
        (-49.8003, d18, None),  # 18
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

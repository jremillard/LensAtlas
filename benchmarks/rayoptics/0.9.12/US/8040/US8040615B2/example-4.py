"""Zoom lens, 11 elements, 6.55 to 61 mm, f/3.5 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (1.0202, 15.63505, 10.13097, 3.47935, 0.153395),
    2: (12.36308, 4.29217, 3.05373, 10.55659, 0.153479),
    3: (15.22189, 1.43336, 12.83541, 0.77491, 0.153784),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.5, 2.4311e-06, 0.0),
    7: (-1.8038, 0.0018793, -1.3317e-05),
    13: (-0.4293, -0.00040758, 0.0),
    22: (-100.0, -0.00033286, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (24.5909, 1.4, 1.92286),  # 1
        (19.4777, 5.2, 1.49782),
        (115.1591, 0.1, None),
        (18.4332, 5.0, 1.49782),
        (195.1358, d5, None),  # 5
        (-80.2684, 1.0, 1.85135),
        (4.3262, 2.2, None),
        (89.295, 1.0, 1.883),
        (15.1775, 0.6, None),
        (10.0334, 1.5, 1.94595),  # 10
        (28.1713, d11, None),
        (0.0, 0.3, None),
        (5.6537, 2.1, 1.51428),
        (-23.6916, 0.9, None),
        (-327.0168, 1.0, 1.83481),  # 15
        (6.293, 0.4, None),
        (10.6945, 1.8, 1.456),
        (-8.9087, 0.0, None),
        (0.0, d19, None),
        (13.0182, 1.0, 2.00069),  # 20
        (8.7558, 2.6, 1.45559),
        (-37.1642, d22, None),
        (0.0, 0.9, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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

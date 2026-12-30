"""Zoom lens, 6 elements, 1 to 2.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.437, 0.619, 0.149),
    2: (0.144, 2.372, 0.149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0003356, -0.04004, 0.1599, -0.2456, 0.1704),
    2: (-0.6902, -0.1829, 0.5102, -1.739, 1.847),
    6: (-0.001792, 0.005774, 1.035, -1.521, 19.17),
    7: (-0.0001476, 0.8746, 1.223, 7.38, 46.14),
    11: (0.0001267, 0.1131, -0.6876, 1.868, -1.156),
    12: (-8.2e-06, 0.4163, -2.107, 5.005, -3.545),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-2.7565, 0.1282, 1.5084),  # 1
        (0.5757, 0.1907, None),
        (1.103, 0.2202, 1.845),
        (2.9951, d4, None),
        (0.0, 0.0233, None),  # 5
        (0.7096, 0.4623, 1.5084),
        (-2.425, 0.0282, None),
        (4.396, 0.3374, 1.8448),
        (-0.8838, 0.258, 1.7218),
        (0.7459, d10, None),  # 10
        (1.7696, 0.3884, 1.5084),
        (-2.1526, 0.2051, None),
        (0.0, 0.1026, 1.5168),
        (0.0, d14, None),  # 14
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

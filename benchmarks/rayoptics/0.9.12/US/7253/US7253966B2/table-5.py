"""Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.4 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d10, d19
    1: (40.91, 37.381754),
    2: (3.99, 74.091737),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -1.6052e-05, -2.7457e-08, 2.0213e-11, -3.4272e-13, 2.1019e-16),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (312.109, 3.01, 1.69895),  # 1
        (-312.109, 0.1, None),
        (64.488, 1.2, 1.8061),
        (18.496, 5.94, None),
        (62.964, 1.0, 1.6968),  # 5
        (19.094, 4.46, None),
        (31.531, 4.47, 1.69895),
        (944.83, 0.2, None),
        (94.199, 1.8, 1.52538),
        (53.793, d10, None),  # 10
        (0.0, 0.6, None),
        (42.43, 2.06, 1.58913),
        (-128.075, 0.54, None),
        (21.28, 6.75, 1.51633),
        (-190.813, 1.63, None),  # 15
        (-41.497, 6.0, 1.6727),
        (18.552, 0.83, None),
        (42.12, 4.37, 1.51742),
        (-23.252, d19, None),  # 19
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

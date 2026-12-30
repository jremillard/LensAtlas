"""Zoom lens, 12 elements, 6.36 to 60 mm, f/2.6 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (1.58729, 22.98517, 9.89944, 2.90783, 1.024719),
    2: (15.69746, 7.63292, 5.01384, 18.06457, 1.024638),
    3: (22.0633, 2.74873, 3.95498, 26.11013, 1.02453),
}

ASPHERES = {  # surface: K, A6, A8
    17: (-1.129, -1.7708e-07, 1.5146e-09),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (49.9711, 1.2, 1.84666),  # 1
        (29.4301, 3.3, 1.696797),
        (5378.9855, 0.1, None),
        (33.8916, 2.3, 1.49782),
        (117.7111, d5, None),  # 5
        (411.5528, 1.0, 1.882997),
        (9.1748, 2.8, None),
        (-14.4058, 1.0, 1.58913),
        (10.8161, 2.3, 1.808095),
        (-352.1299, d10, None),  # 10
        (0.0, 0.5, None),
        (14.2018, 2.3, 1.563839),
        (-19.3736, 1.4, None),
        (-12.1858, 1.0, 1.84666),
        (-32.4283, d15, None),  # 15
        (103.3476, 2.2, 1.80432),
        (-16.9719, 0.1, None),
        (8.5267, 3.6, 1.49782),
        (-17.5207, 1.1, 1.882997),
        (9.6921, d20, None),  # 20
        (14.2621, 1.9, 1.531717),
        (75.3615, 5.0, None),
        (0.0, 1.6, 1.54437),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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

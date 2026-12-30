"""Zoom lens, 18 elements, 6.1 to 14.6 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.31  # no value depends on it

POSITIONS = {  # d10, d19, d25, d32, d36
    1: (8.465, 0.426, 2.093, 1.5, 1.100655),
    2: (2.542, 2.082, 0.904, 3.329, 1.095987),
    3: (0.64, 3.219, 0.171, 4.914, 1.08981),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.00010011, 3.1421e-06, -2.4188e-07, 1.0941e-08, -2.7866e-10),
    25: (0.0, 2.6215e-05, 1.1503e-05, 2.9046e-06, -4.9935e-07, 4.0222e-08),
    29: (0.0, 0.00011456, -7.1256e-06, -3.5526e-07, 9.1826e-08, -9.1325e-09),
}  # fmt: skip


def rows(d10, d19, d25, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (74.634, 1.15, 1.58913),  # 1
        (-43.128, 0.043, None),
        (19.757, 0.384, 1.713),
        (6.804, 1.898, None),
        (-46.09, 0.6, 1.70154),  # 5
        (-30.433, 0.426, None),
        (-13.558, 0.32, 1.7725),
        (11.276, 0.331, None),
        (12.839, 1.1, 1.84666),
        (102.052, d10, None),  # 10
        (0.0, 0.107, None),
        (17.415, 0.256, 1.84666),
        (8.744, 2.0, 1.67),
        (-21.322, 0.032, None),
        (11.405, 0.256, 1.84666),  # 15
        (7.416, 1.5, 1.6968),
        (34.819, 0.032, None),
        (9.18, 1.2, 1.691),
        (29.626, d19, None),
        (0.0, 0.299, None),  # 20
        (-231.114, 0.682, 1.7552),
        (-6.563, 0.243, 1.60311),
        (8.031, 0.981, None),
        (-5.487, 0.213, 1.618),
        (-26.911, d25, None),  # 25
        (70.009, 0.213, 1.84666),
        (9.638, 0.182, None),
        (11.871, 1.8, 1.7725),
        (-6.346, 0.032, None),
        (11.539, 2.1, 1.51742),  # 30
        (-5.019, 0.213, 1.834),
        (4946.087, d32, None),
        (0.0, 4.0, 1.5168),
        (0.0, 1.0, None),
        (0.0, 2.0, 1.5168),  # 35
        (-22.222, d36, None),  # 36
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

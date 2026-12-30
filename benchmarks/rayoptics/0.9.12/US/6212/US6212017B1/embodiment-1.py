"""Zoom lens, 14 elements, 24.86 to 82 mm, f/3.7 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d27
    1: (2.49, 17.11, 6.72, 38.5),
    2: (10.7, 8.11, 2.96, 55.16),
    3: (25.3, 3.04, 1.0, 71.25),
}

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.2e-05),
    24: (-1.0, -4.0066e-05),
}  # fmt: skip


def rows(d5, d12, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (31783.807, 1.5, 1.84666),  # 1
        (123.864, 5.6, 1.6968),
        (-240.094, 0.1, None),
        (53.214, 5.0, 1.6968),
        (166.181, d5, None),  # 5
        (118.092, 1.1, 1.804),
        (16.017, 4.71, None),
        (-69.92, 3.6, 1.72825),
        (-17.754, 1.2, 1.804),
        (44.049, 0.1, None),  # 10
        (29.045, 2.6, 1.84666),
        (84.385, d12, None),
        (0.0, 1.2, None),
        (32.014, 3.2, 1.58913),
        (813.795, 0.1, None),  # 15
        (28.365, 3.4, 1.51633),
        (-183.545, 1.37, None),
        (-29.178, 1.1, 1.62588),
        (-55037.039, d19, None),
        (38.529, 3.0, 1.58913),  # 20
        (-159.02, 0.15, None),
        (30.157, 4.6, 1.6968),
        (-40.923, 0.1, None),
        (-506.806, 1.0, 1.8061),
        (19.288, 3.44, None),  # 25
        (-49.691, 2.0, 1.801),
        (-37.872, d27, None),  # 27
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

"""Zoom lens, 9 elements, 1 to 6.59 mm, f/3.52 to 6.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d9, d12, d15, d17, d19
    1: (0.078, 2.082, 0.691, 0.979, 0.29, 0.273503),
    2: (1.275, 0.882, 1.041, 2.092, 0.026, 0.274344),
    3: (2.204, 0.291, 1.432, 2.263, 0.056, 0.27015),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.150416, -0.0475468),
    5: (0.9046, 0.146891, 0.0502663),
    11: (-1.1038, -0.0826855, -0.043873),
    12: (0.0, -0.0230199, 0.0),
    15: (0.0, 0.225214, 0.0665918),
    16: (0.0, -0.0158512, 0.0320069),
}  # fmt: skip


def rows(d3, d9, d12, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3.3019, 0.117, 1.92286),  # 1
        (1.9925, 0.702, 1.835),
        (13.2532, d3, None),
        (12.652, 0.126, 1.883),
        (1.1873, 0.402, None),  # 5
        (-5.1283, 0.087, 1.72317),
        (1.7476, 0.106, None),
        (1.5905, 0.191, 1.94595),
        (2.8885, d9, None),
        (0.0, 0.194, None),  # 10
        (1.5651, 0.431, 1.59201),
        (-1.8863, d12, None),
        (-5.9528, 0.313, 1.88515),
        (-0.6803, 0.107, 1.7552),
        (2.5339, d15, None),  # 15
        (9.4104, 0.348, 1.618),
        (-2.2171, d17, None),
        (0.0, 0.181, 1.51633),
        (0.0, d19, None),  # 19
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

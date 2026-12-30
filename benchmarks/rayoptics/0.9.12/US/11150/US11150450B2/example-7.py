"""Zoom lens, 18 elements, 19.052 to 268.951 mm, f/3.59 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d28, d31
    1: (1.768, 31.841, 1.576, 7.356, 2.088, 35.034719),
    2: (28.614, 8.815, 6.118, 2.814, 9.323, 60.83838),
    3: (69.445, 2.626, 6.588, 2.343, 1.986, 92.377924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (23.627, 3.4125e-05, -1.0678e-08, 4.3372e-10, -3.4365e-12, 7.5166e-15),
    23: (0.0, -8.0329e-06, -6.8365e-09, -1.4852e-10, 7.2251e-13, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (81.334, 1.576, 1.84666),  # 1
        (58.713, 8.749, 1.48749),
        (1143.504, 0.131, None),
        (79.732, 5.246, 1.48749),
        (383.047, d5, None),  # 5
        (65.579, 1.182, 1.8042),
        (14.138, 7.109, None),
        (-34.361, 1.182, 1.8042),
        (73.648, 0.131, None),
        (31.477, 4.458, 1.84666),  # 10
        (-44.838, 0.852, None),
        (-27.237, 1.182, 1.7725),
        (0.0, d13, None),
        (0.0, 1.313, None),
        (22.141, 3.287, 1.618),  # 15
        (53.768, 0.197, 1.5138),
        (91.605, 2.871, None),
        (88.218, 1.182, 1.84666),
        (30.773, 6.094, 1.497),
        (-26.232, d20, None),  # 20
        (-120.734, 1.182, 1.7725),
        (15.355, 4.001, 1.68893),
        (56.639, d23, None),
        (132.608, 3.481, 1.58913),
        (-32.196, 1.231, None),  # 25
        (27.037, 5.698, 1.54814),
        (-25.78, 1.313, 1.92119),
        (-260.537, d28, None),
        (296.776, 1.973, 1.84666),
        (-72.803, 1.182, 1.7725),  # 30
        (35.286, d31, None),  # 31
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
print(json.dumps(out))

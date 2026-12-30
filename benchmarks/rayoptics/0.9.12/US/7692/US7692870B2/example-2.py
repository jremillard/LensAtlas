"""Zoom lens, 12 elements, 1 to 18.776 mm, f/2.87 to 4.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d12, d17, d19, d22, d24
    1: (0.141, 7.493, 1.441, 0.395, 1.885, 1.669, 0.220372),
    2: (2.203, 3.863, 0.028, 1.996, 1.032, 2.522, 0.219967),
    3: (5.149, 1.285, 0.589, 2.636, 0.484, 3.07, 0.220348),
    4: (6.842, 0.597, 0.269, 2.956, 1.979, 1.574, 0.220883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.2267, -0.00753075, 9.80418e-07, -0.000741406, 0.000625055),
    20: (-1.9803, -0.000355047, 0.00203291, -0.00173856, 0.000539025),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (11.511, 0.358, 1.90366),  # 1
        (6.508, 1.218, 1.497),
        (-156.675, 0.038, None),
        (6.292, 0.534, 1.603),
        (30.571, d5, None),  # 5
        (13.388, 0.132, 1.755),
        (1.645, 1.058, None),
        (-7.344, 0.113, 1.755),
        (4.406, 0.066, None),
        (3.098, 0.437, 1.92286),  # 10
        (9.643, d11, None),
        (0.0, d12, None),
        (2.718, 0.753, 1.618),
        (-6.815, 0.019, None),
        (2.333, 0.482, 1.603),  # 15
        (9.712, 0.113, 1.8061),
        (1.694, d17, None),
        (-4.705, 0.113, 1.8061),
        (-6.883, d19, None),
        (3.426, 0.51, 1.58913),  # 20
        (-3.371, 0.104, 1.92286),
        (-4.857, d22, None),
        (0.0, 0.269, 1.5168),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))

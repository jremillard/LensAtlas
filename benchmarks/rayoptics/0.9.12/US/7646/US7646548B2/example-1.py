"""Zoom lens, 12 elements, 2.81 to 25.54 mm, f/1.85 to 2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d23
    1: (0.5, 14.712, 7.418, 1.0, 0.802365),
    2: (7.645, 7.567, 3.944, 4.474, 0.802331),
    3: (13.556, 1.656, 3.666, 4.752, 0.801909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -6.266e-05, -1.1551e-05, 1.0273e-06, -2.4031e-08),
    17: (0.0, -7.8487e-05, 2.092e-06, -9.5471e-08, 2.0499e-09),
    20: (0.0, -0.00021209, -3.4048e-07, 4.3077e-08, -1.2019e-09),
}  # fmt: skip


def rows(d5, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (48.322, 0.7, 1.84666),  # 1
        (18.6766, 3.08, 1.62041),
        (-113.4087, 0.2, None),
        (17.1592, 2.11, 1.7725),
        (60.8291, d5, None),  # 5
        (60.8291, 0.4, 1.883),
        (5.5185, 2.04, None),
        (-7.34, 0.4, 1.835),
        (5.9722, 1.88, 1.92286),
        (-33.2658, d10, None),  # 10
        (-26.7336, 0.6, 1.7725),
        (-33.7334, 1.0, None),
        (0.0, 3.12, None),
        (24.6742, 2.2, 1.5168),
        (-7.0293, 0.4, 1.883),  # 15
        (-11.434, d16, None),
        (26.1724, 2.5, 1.48749),
        (-7.8043, 0.4, 1.84666),
        (-11.0764, d19, None),
        (-50.0, 1.24, 1.58913),  # 20
        (-13.4192, 0.4, None),
        (0.0, 13.88, 1.5168),
        (0.0, d23, None),  # 23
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

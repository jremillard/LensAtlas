"""Zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.19  # no value depends on it

POSITIONS = {  # d8, d12, d14
    1: (7.536, 2.001, 2.351),
    2: (3.882, 5.537, 2.468),
    3: (0.399, 1.492, 9.996),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.005851, -0.0004124, -1.282e-05),
    6: (0.0, -0.006494, 0.003135, -0.0003497),
    7: (0.0, -0.014605, 0.002575, -0.0002867),
    8: (0.0, -0.005492, -0.0001503, -4.49e-05),
    9: (0.0, -0.002841, -0.0002563, -0.0001386),
    10: (0.0, 0.006998, -0.001902, 7.729e-05),
    11: (0.0, 0.001553, -0.003471, 0.000549),
    12: (0.0, -0.00017, -0.001412, 0.0004615),
    13: (0.0, -0.00168, 1.058e-05, -5.969e-05),
    14: (0.0, -0.001795, 6.903e-06, -4.768e-05),
}  # fmt: skip


def rows(d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.5, 1.7725),  # 1
        (5.62, 0.73, None),
        (0.0, 4.27, 1.744),
        (0.0, 0.1, None),
        (39.0, 0.5, 1.54358),  # 5
        (3.65, 0.23, None),
        (4.2, 1.13, 1.60641),
        (19.44, d8, None),
        (3.455, 2.0, 1.4971),
        (-4.695, 0.76, None),  # 10
        (55.63, 0.6, 1.60641),
        (3.55, d12, None),
        (0.0, 1.0, 1.54358),
        (-12.73, d14, None),
        (0.0, 3.6, 1.744),  # 15
        (0.0, 0.2, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.2, None),  # 18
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

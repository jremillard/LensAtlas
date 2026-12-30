"""Zoom lens, 13 elements, 36.033 to 103 mm, f/3.6 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.8185, 14.4699, 8.7976, 41.48586),
    2: (14.9331, 8.8867, 7.5612, 48.30543),
    3: (25.9585, 2.4707, 8.2439, 54.03872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.308e-06, -9.156e-08, 7.541e-10, -3.154e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.396, 3.8, 1.6968),
        (52.877, d5, None),  # 5
        (61.938, 1.5, 1.6968),
        (13.009, 5.1, None),
        (-24.778, 2.4, 1.80458),
        (-16.249, 1.2, 1.7481),
        (172.526, 0.2, None),  # 10
        (29.98, 2.3, 1.80458),
        (80.762, d12, None),
        (42.555, 3.5, 1.5168),
        (-38.088, 0.1, None),
        (21.789, 6.2, 1.50137),  # 15
        (-21.658, 3.0, 1.80384),
        (56.88, d17, None),
        (293.077, 4.5, 1.6172),
        (-22.932, 0.1, None),
        (80.751, 3.3, 1.6516),  # 20
        (-61.128, 2.4, None),
        (-19.591, 1.2, 1.79631),
        (-274.524, d23, None),  # 23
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

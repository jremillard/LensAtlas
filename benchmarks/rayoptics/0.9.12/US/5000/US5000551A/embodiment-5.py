"""Zoom lens, 13 elements, 36.033 to 103.012 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.5511, 14.333, 9.6254, 41.19758),
    2: (12.3989, 8.2455, 8.2565, 51.03992),
    3: (23.1064, 2.2345, 7.8965, 59.52724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.616e-06, -8.343e-08, 6.9071e-10, -2.864e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.634, 3.8, 1.7335),
        (51.679, d5, None),  # 5
        (51.492, 1.5, 1.7481),
        (13.662, 5.1, None),
        (-24.72, 2.8, 1.80458),
        (-14.348, 1.2, 1.77279),
        (418.286, 0.2, None),  # 10
        (30.648, 1.9, 1.80458),
        (64.282, d12, None),
        (48.21, 3.5, 1.5168),
        (-37.593, 0.1, None),
        (21.267, 6.2, 1.50137),  # 15
        (-21.285, 3.0, 1.80384),
        (62.757, d17, None),
        (340.249, 4.5, 1.713),
        (-23.909, 0.1, None),
        (91.716, 3.3, 1.6516),  # 20
        (-72.874, 2.4, None),
        (-19.349, 1.2, 1.79631),
        (-285.532, d23, None),  # 23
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

"""Zoom lens, 13 elements, 35.9981 to 103.0187 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.5844, 14.6271, 9.199, 41.3233),
    2: (12.4303, 8.5396, 7.8301, 51.1822),
    3: (23.1397, 2.5286, 7.4701, 59.7216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.279e-06, -8.209e-08, 6.91e-10, -2.805e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (116.278, 1.5, 1.86074),  # 1
        (58.806, 7.3, 1.5186),
        (-124.613, 0.1, None),
        (33.356, 3.8, 1.6968),
        (52.494, d5, None),  # 5
        (75.327, 1.5, 1.6968),
        (13.051, 5.4, None),
        (-24.719, 1.2, 1.6968),
        (109.615, 0.2, None),
        (29.74, 3.3, 1.80458),  # 10
        (-75.999, 1.2, 1.84042),
        (158.365, d12, None),
        (45.324, 3.2, 1.5168),
        (-38.885, 0.1, None),
        (21.606, 6.2, 1.5186),  # 15
        (-21.375, 3.0, 1.80454),
        (54.807, d17, None),
        (375.899, 4.5, 1.62041),
        (-23.234, 0.1, None),
        (74.386, 3.3, 1.65844),  # 20
        (-56.208, 2.4, None),
        (-20.007, 1.2, 1.80454),
        (-829.763, d23, None),  # 23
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

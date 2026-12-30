"""Zoom lens, 12 elements, 28.8 to 103 mm, f/3.5 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d23
    1: (2.014, 14.581, 6.093, 43.415),
    2: (13.477, 8.142, 4.215, 55.574),
    3: (27.014, 1.416, 3.065, 71.302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.355e-06, -1.877e-08, -5.232e-12, -7.221e-14),
    22: (0.0, -2.159e-05, -3.769e-08, -1.285e-10, 4.333e-13),
}  # fmt: skip


def rows(d5, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (150.0, 1.6, 1.86074),  # 1
        (65.193, 7.5, 1.5168),
        (-201.063, 0.1, None),
        (38.552, 4.7, 1.67025),
        (92.468, d5, None),  # 5
        (50.334, 1.5, 1.74443),
        (11.892, 6.0, None),
        (-30.162, 1.2, 1.77279),
        (21.082, 2.5, 1.86074),
        (89.406, 0.4, None),  # 10
        (26.791, 2.3, 1.86074),
        (47.408, d12, None),
        (0.0, 1.5, None),
        (31.605, 4.0, 1.50137),
        (-56.214, 0.1, None),  # 15
        (22.191, 5.0, 1.56384),
        (-24.447, 2.0, 1.80384),
        (39.928, 4.5, None),
        (0.0, d19, None),
        (38.981, 6.0, 1.62041),  # 20
        (-25.65, 2.3, None),
        (-27.587, 1.8, 1.86994),
        (-93.762, d23, None),  # 23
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

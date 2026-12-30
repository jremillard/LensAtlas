"""Zoom lens, 10 elements, 28.8 to 49 mm, f/4.1 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (10.2529, 4.827928),
    2: (6.7286, 11.591584),
    3: (2.0511, 26.865071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 1.768e-06, 2.898e-08, -3.755e-10, 7.895e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (26.361, 3.3, 1.7481),  # 1
        (42.652, 2.6, None),
        (-31.414, 2.0, 1.84042),
        (11.592, 8.6, 1.57501),
        (-39.382, 0.6, None),  # 5
        (25.636, 2.4, 1.7481),
        (0.0, 0.5, None),
        (0.0, 3.6, 1.5186),
        (-12.813, 1.7, 1.86074),
        (-18.442, 2.51, None),  # 10
        (0.0, 1.2, 1.7481),
        (-106.23, d12, None),
        (-22.651, 3.3, 1.84042),
        (-15.995, 2.5, None),
        (-14.584, 1.4, 1.80384),  # 15
        (-18.925, 2.8, None),
        (-12.278, 1.3, 1.62041),
        (-141.764, d18, None),  # 18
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

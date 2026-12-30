"""Zoom lens, 10 elements, 28.8 to 68.501 mm, f/4.1 to 9.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.2254, 3.16294),
    2: (5.8415, 18.276748),
    3: (1.5153, 42.642701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -8.892e-06, 1.322e-07, -7.632e-10, 1.216e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.509, 3.3, 1.67025),  # 1
        (30.282, 3.2, None),
        (-32.379, 2.0, 1.84042),
        (11.335, 8.6, 1.57501),
        (-38.801, 0.6, None),  # 5
        (24.911, 2.4, 1.6968),
        (0.0, 0.5, None),
        (0.0, 4.0, 1.50137),
        (-11.12, 1.3, 1.86074),
        (-16.119, 2.4, None),  # 10
        (0.0, 1.2, 1.86074),
        (-118.782, d12, None),
        (-17.401, 3.3, 1.80218),
        (-12.731, 2.5, None),
        (-11.868, 1.4, 1.80384),  # 15
        (-18.0, 2.8, None),
        (-12.6, 1.3, 1.62041),
        (-77.705, d18, None),  # 18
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

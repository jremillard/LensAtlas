"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (36.207, 34.6),
    2: (15.388, 45.7),
    3: (2.258, 63.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.3202, 1.1404e-06, 4.8004e-09, -4.8534e-11),
    8: (0.0, -1.1014e-05, -5.4627e-08, 1.6032e-09),
    11: (0.0155, -0.00012821, -7.9347e-07, -2.1236e-08),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (106.284, 1.8, 1.834),  # 1
        (17.355, 6.85, None),
        (26.658, 3.8, 1.84666),
        (50.879, d4, None),
        (12.187, 3.0, 1.497),  # 5
        (53.19, 1.4, None),
        (0.0, 1.0, None),
        (26.721, 5.07, 1.56384),
        (-48.109, 1.5, 1.7552),
        (63.692, 3.45, None),  # 10
        (-23.361, 1.8, 1.72916),
        (-53.602, d12, None),  # 12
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

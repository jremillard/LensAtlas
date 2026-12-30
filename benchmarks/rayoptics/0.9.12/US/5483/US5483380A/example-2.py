"""Zoom lens, 9 elements, 28.84 to 82.5 mm, f/4.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12, d18
    1: (3.232, 0.615, 13.38, 4.132577),
    2: (2.506, 1.341, 6.687, 23.258436),
    3: (3.094, 0.753, 2.45, 54.901076),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.5716e-06, 1.7822e-08, -2.2029e-09),
}  # fmt: skip


def rows(d2, d8, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-32.658, 1.3, 1.65844),  # 1
        (119.635, d2, None),
        (28.959, 2.802, 1.60342),
        (-193.846, 1.958, None),
        (-17.02, 2.115, 1.834),  # 5
        (-63.355, 0.22, None),
        (159.253, 3.75, 1.51633),
        (-19.431, d8, None),
        (26.696, 5.89, 1.53996),
        (-10.193, 1.2, 1.8061),  # 10
        (-18.823, 0.8, None),
        (0.0, d12, None),
        (-41.68, 3.583, 1.59551),
        (-14.813, 1.127, None),
        (-16.38, 1.2, 1.744),  # 15
        (-44.98, 4.517, None),
        (-12.606, 1.8, 1.6968),
        (-65.414, d18, None),  # 18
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

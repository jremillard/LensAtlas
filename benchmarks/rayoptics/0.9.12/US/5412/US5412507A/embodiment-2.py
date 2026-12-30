"""Zoom lens, 17 elements, 36 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d29
    1: (2.8253, 15.9704, 14.8202, 38.004553),
    2: (14.691, 8.8152, 10.1098, 46.795991),
    3: (25.1765, 1.9895, 6.45, 53.750824),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (18.3962, 2.6631e-06, -1.7939e-08, 7.3927e-11, -1.0574e-13),
    28: (-23.8385, -6.2356e-07, 5.1236e-09, -2.985e-11, 7.3686e-14),
}  # fmt: skip


def rows(d5, d14, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (119.974, 2.5, 1.84666),  # 1
        (60.149, 10.5, 1.64),
        (-348.923, 0.1, None),
        (37.372, 6.0, 1.64),
        (63.013, d5, None),  # 5
        (83.553, 1.5, 1.713),
        (19.738, 6.75, None),
        (-31.93, 1.6, 1.84042),
        (20.195, 3.8, 1.64831),
        (80.799, 0.35, None),  # 10
        (45.342, 6.3, 1.80458),
        (-24.924, 0.3, None),
        (-23.841, 1.5, 1.90265),
        (-242.922, d14, None),
        (92.536, 10.0, 1.5168),  # 15
        (-22.482, 1.6, 1.79631),
        (-56.576, 0.1, None),
        (42.872, 9.0, 1.5168),
        (-35.556, 1.6, 1.90265),
        (-100.536, d20, None),  # 20
        (72.267, 10.0, 1.713),
        (-26.741, 1.8, 1.79631),
        (-54.468, 0.1, None),
        (39.489, 6.0, 1.62041),
        (747.861, 5.05, None),  # 25
        (-42.878, 1.8, 1.84042),
        (40.245, 4.3, None),
        (80.1, 3.6, 1.5168),
        (-179.052, d29, None),  # 29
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

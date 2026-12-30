"""Zoom lens, 10 elements, 5.3 to 30.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 16.52, 2.57, 3.519, 3.0),
    2: (10.5, 7.02, 1.207, 4.882, 3.0),
    3: (14.92, 2.6, 2.946, 3.143, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.0002, -7.9e-05, 8.1e-06, -5.6e-07),
    12: (0.0, 0.00044, 7.5e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (32.36, 1.0, 1.71736),  # 1
        (14.94, 5.76, 1.51823),
        (248.6, 0.25, None),
        (15.27, 4.26, 1.492),
        (81.18, d5, None),  # 5
        (94.84, 1.3, 1.492),
        (4.05, 3.17, None),
        (-11.76, 0.7, 1.6727),
        (5.8, 2.37, 1.84666),
        (-143.6, d10, None),  # 10
        (8.98, 2.26, 1.492),
        (-31.65, d12, None),
        (23.17, 0.7, 1.84666),
        (5.78, 3.1, 1.6779),
        (-14.87, d15, None),  # 15
        (0.0, 4.6, 1.5168),
        (0.0, d17, None),  # 17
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

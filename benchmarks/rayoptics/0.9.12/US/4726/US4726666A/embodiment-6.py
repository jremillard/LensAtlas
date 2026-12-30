"""Zoom lens, 10 elements, 28.84 to 68.38 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (35.52, 36.174276),
    2: (15.0, 47.516357),
    3: (0.8, 66.127097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (-59.6686, -3.98098e-06, -7.66004e-08, -5.65091e-10, -1.09887e-11, 7.38007e-14),
    20: (-8.22236, 2.38031e-05, -5.63324e-08, -1.24439e-09, 7.39359e-12, -4.08079e-14),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (76.642, 4.3, 1.58913),  # 1
        (260.226, 0.2, None),
        (76.908, 1.8, 1.834),
        (22.513, 6.6, None),
        (8999.654, 1.4, 1.713),  # 5
        (34.871, 4.97, None),
        (36.119, 4.3, 1.80518),
        (133.249, d8, None),
        (27.418, 3.4, 1.61272),
        (117.122, 2.3, None),  # 10
        (23.889, 3.4, 1.60311),
        (44.828, 0.2, None),
        (21.648, 3.4, 1.60311),
        (35.021, 1.0, None),
        (161.515, 4.0, 1.84666),  # 15
        (16.01, 2.68, None),
        (24.944, 3.9, 1.62004),
        (-59.545, 1.9, None),
        (-94.452, 1.5, 1.8044),
        (1450.654, d20, None),  # 20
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

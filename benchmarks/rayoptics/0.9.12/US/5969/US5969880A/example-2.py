"""Zoom lens, 9 elements, 39 to 135 mm, f/4.6 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.13, 14.66, 10.07),
    2: (9.85, 8.33, 29.45),
    3: (18.63, 3.22, 65.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 3.3482e-05, 0.0, 0.0),
    14: (0.0, 7.5727e-05, 1.4211e-07, 3.5816e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-27.434, 1.5, 1.84666),  # 1
        (-36.338, 0.1, None),
        (45.392, 3.22, 1.48749),
        (-45.392, d4, None),
        (-18.075, 1.5, 1.883),  # 5
        (33.467, 0.2, None),
        (19.425, 2.2, 1.834),
        (10.59, 4.0, 1.68893),
        (-45.756, 1.53, None),
        (28.142, 2.0, 1.84666),  # 10
        (14.75, 3.6, 1.66625),
        (-22.786, 1.0, None),
        (0.0, d13, None),
        (-43.507, 2.95, 1.58547),
        (-22.619, 3.25, None),  # 15
        (-10.574, 1.5, 1.6968),
        (-353.285, d17, None),  # 17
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

"""Zoom lens, 11 elements, 39.3 to 160.05 mm, f/4.5 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19
    1: (3.55, 16.38, 9.352166),
    2: (20.85, 5.51, 49.996107),
    3: (27.02, 2.3, 81.934747),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.9305e-05, -4.0046e-08, 1.0096e-09),
    15: (0.0, 3.2289e-05, -4.9356e-08, 1.4358e-09),
}  # fmt: skip


def rows(d5, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-31.543, 1.5, 1.7432),  # 1
        (51.477, 4.39, 1.48749),
        (-23.584, 0.1, None),
        (32.049, 2.81, 1.48749),
        (-307.465, d5, None),  # 5
        (-15.12, 1.5, 1.83481),
        (14.859, 2.74, 1.84666),
        (106.935, 0.1, None),
        (21.309, 2.6, 1.84666),
        (12.807, 2.58, 1.60311),  # 10
        (-37.38, 0.1, None),
        (81.734, 2.71, 1.58913),
        (-18.383, 1.0, None),
        (0.0, d14, None),
        (-46.612, 2.03, 1.58547),  # 15
        (-26.197, 5.33, None),
        (-13.55, 1.5, 1.804),
        (60.033, 2.42, 1.80518),
        (-275.447, d19, None),  # 19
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

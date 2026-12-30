"""Zoom lens, 10 elements, 46.6 to 77.2 mm, f/3.3 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (13.36, 18.53),
    2: (8.98, 29.47),
    3: (2.0, 58.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 1.594e-05, 1.684e-08, 1.003e-10),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (48.74, 2.0, 1.73868),  # 1
        (18.772, 7.22, None),
        (500.0, 2.6, 1.49),
        (-170.0, 0.61, None),
        (62.869, 3.6, 1.56696),  # 5
        (109.928, 7.71, None),
        (19.579, 3.2, 1.6204),
        (27.438, 10.46, None),
        (36.724, 4.12, 1.51633),
        (-32.458, 1.4, 1.80518),  # 10
        (1184.906, 1.0, None),
        (-331.025, 2.2, 1.73077),
        (-31.207, 1.2, None),
        (0.0, d14, None),
        (-104.024, 3.6, 1.61584),  # 15
        (-30.487, 3.07, None),
        (-40.798, 1.6, 1.78),
        (-196.213, 4.52, None),
        (-22.218, 2.0, 1.7725),
        (-78.521, d20, None),  # 20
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

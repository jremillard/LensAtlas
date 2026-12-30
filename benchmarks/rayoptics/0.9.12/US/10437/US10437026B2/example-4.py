"""Zoom lens, 13 elements, 18.5 to 53.6 mm, f/3.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (29.72, 1.0, 11.32, 45.174344),
    2: (8.84, 9.3, 5.31, 56.501514),
    3: (2.02, 13.87, 1.5, 71.375565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.242e-05, 1.02e-08, 1.0764e-10, 6.2354e-14),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (90.25, 1.9, 1.5168),  # 1
        (16.6, 0.15, 1.5539),
        (13.845, 10.7, None),
        (-170.312, 1.4, 1.5168),
        (55.92, 0.1, None),  # 5
        (33.079, 2.8, 1.8467),
        (56.888, d7, None),
        (42.316, 1.0, 1.6889),
        (17.208, 4.0, 1.5168),
        (-119.089, 0.1, None),  # 10
        (22.273, 2.5, 1.4875),
        (-369.961, d12, None),
        (0.0, 1.5, None),
        (-37.195, 2.1, 1.8052),
        (-14.987, 1.0, 1.7725),  # 15
        (51.526, 2.0, None),
        (59.269, 1.5, 1.5168),
        (83.855, d18, None),
        (-82.278, 2.2, 1.7725),
        (-23.946, 0.1, None),  # 20
        (55.755, 4.3, 1.5182),
        (-19.219, 1.0, 1.8052),
        (-68.528, d23, None),  # 23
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

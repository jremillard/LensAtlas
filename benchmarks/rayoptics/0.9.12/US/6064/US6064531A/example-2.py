"""Zoom lens, 5 elements, 36.166 to 67.496 mm, f/4.662 to 7.041. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (3.19434, 10.83792, 11.864502),
    2: (11.97963, 2.0, 36.679665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00011626, 1.1199e-06, -1.8065e-08, 4.5837e-10),
    9: (0.0, 7.4813e-05, 5.3824e-07, -7.3038e-09, 3.5522e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (14.7086, 2.6, 1.72916),  # 1
        (38.5965, 1.6368, 1.84666),
        (21.3065, d3, None),
        (0.0, 3.4559, None),
        (-7.0618, 1.3249, 1.58423),  # 5
        (-9.848, 0.1, None),
        (-94.0367, 3.5, 1.52542),
        (-9.7318, d8, None),
        (-14.7512, 1.9, 1.52542),
        (455.8349, d10, None),  # 10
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
print(json.dumps(out))

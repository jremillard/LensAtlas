"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.47 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 9.811, 6.99862),
    2: (7.059, 6.252, 17.074476),
    3: (9.811, 3.5, 30.650793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.9134e-05, 3.0956e-07, 2.0235e-09, 2.1753e-10),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (13.4718, 1.4979, 1.80518),  # 1
        (10.6506, 2.7238, 1.48749),
        (20.152, d3, None),
        (0.0, 1.8, None),
        (-10.8115, 1.0, 1.58913),  # 5
        (-24.3782, 1.9453, None),
        (-59.646, 2.2517, 1.6398),
        (-18.0044, 0.1, None),
        (40.4117, 1.0004, 1.80518),
        (18.5561, 3.8955, 1.60729),  # 10
        (-21.372, d11, None),
        (-16.268, 2.0194, 1.6398),
        (-14.0288, 0.2, None),
        (-48.3696, 1.4, 1.7725),
        (296.6189, 5.0, None),  # 15
        (-14.3611, 1.7, 1.72916),
        (-44.1027, d17, None),  # 17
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

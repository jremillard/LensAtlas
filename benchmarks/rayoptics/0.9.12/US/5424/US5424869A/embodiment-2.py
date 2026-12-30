"""Zoom lens, 10 elements, 5.3 to 30.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 14.76, 3.967, 3.439, 3.0),
    2: (10.52, 5.24, 1.71, 5.698, 3.0),
    3: (13.16, 2.6, 2.688, 4.719, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.9e-07, -1.38e-08, 5.91e-11, 0.0),
    7: (0.0, -0.00017, 4.43e-05, -5.7e-06, 3.1e-07),
    12: (0.0, 0.00039, -2.95e-06, 1.14e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.58, 1.0, 1.80518),  # 1
        (17.11, 4.92, 1.5168),
        (-104.81, 0.25, None),
        (13.61, 2.83, 1.492),
        (31.98, d5, None),  # 5
        (38.13, 1.3, 1.492),
        (4.455, 2.96, None),
        (-9.18, 0.7, 1.72342),
        (5.56, 2.42, 1.84666),
        (237.4, d10, None),  # 10
        (9.88, 2.26, 1.492),
        (-25.07, d12, None),
        (13.27, 0.7, 1.84666),
        (5.89, 3.2, 1.58913),
        (-15.62, d15, None),  # 15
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

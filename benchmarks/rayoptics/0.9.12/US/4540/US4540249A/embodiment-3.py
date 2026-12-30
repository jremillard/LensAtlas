"""Zoom lens, 8 elements, 21.5 to 34.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (22.6, 38.06),
    2: (0.6, 51.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.14e-05, 1.23e-08, -5.72e-11, 5.823e-13),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (67.667, 2.4, 1.78797),  # 1
        (19.923, 3.0, None),
        (32.887, 2.0, 1.49108),
        (19.102, 14.95, None),
        (30.337, 5.0, 1.72825),  # 5
        (41.162, d6, None),
        (66.543, 3.5, 1.6727),
        (-152.688, 1.0, None),
        (0.0, 2.0, None),
        (19.809, 10.0, 1.48749),  # 10
        (-125.581, 3.16, None),
        (-22.325, 1.5, 1.79504),
        (31.687, 2.0, None),
        (-48.87, 3.5, 1.50137),
        (-15.939, 0.4, None),  # 15
        (67.545, 5.0, 1.5186),
        (-37.8, d17, None),  # 17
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

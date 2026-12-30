"""Zoom lens, 5 elements, 28.77 to 67.92 mm, f/4.65 to 10.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.53758, 6.95973),
    2: (4.89457, 21.18914),
    3: (1.8, 43.57618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0006, -0.00037009, -1.6781e-05, 1.8767e-09, -4.8619e-11),
    4: (-0.0006, -9.7803e-05, -1.8403e-05, 2.4915e-07, -1.9281e-10),
    8: (-0.0676, 0.0001276, 1.3528e-06, 6.7308e-09, -2.5092e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-107.9718, 1.0, 1.7847),  # 1
        (64.1717, 0.3, None),
        (13.3407, 1.5, 1.69895),
        (12.6075, 2.9915, None),
        (67.2422, 2.8, 1.51633),  # 5
        (-8.8612, 0.8, None),
        (0.0, d7, None),
        (-33.1951, 2.147, 1.57501),
        (-24.5356, 4.7422, None),
        (-8.0474, 1.2, 1.72916),  # 10
        (-25.0093, d11, None),  # 11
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

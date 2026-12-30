"""Zoom lens, 12 elements, 5.91 to 56.6 mm, f/2.9 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (1.12, 22.56, 12.1, 0.8, 6.28),
    2: (12.75, 10.93, 8.26, 4.63, 6.28),
    3: (20.92, 2.76, 11.38, 1.52, 6.28),
}

ASPHERES = {  # surface: K, A4, A6
    13: (-1.0, 3.379e-06, 0.0),
    16: (-1.0, 6.6354e-05, 2.9304e-06),
    17: (-1.0, 0.00015598, 2.8865e-06),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (62.132, 1.4, 1.84666),  # 1
        (28.852, 6.03, 1.48749),
        (-100.0, 0.1, None),
        (25.25, 4.09, 1.7725),
        (91.368, d5, None),  # 5
        (104.871, 0.9, 1.883),
        (8.619, 2.46, None),
        (-19.286, 3.27, 1.84666),
        (-6.776, 0.9, 1.883),
        (17.947, 0.39, None),  # 10
        (15.516, 1.96, 1.72825),
        (-104.266, d12, None),
        (11.248, 2.62, 1.43312),
        (-18.768, 0.9, 1.62588),
        (-106.721, d15, None),  # 15
        (11.746, 3.0, 1.58913),
        (-58.024, 3.77, None),
        (28.438, 1.0, 1.71736),
        (5.672, 3.0, 1.51742),
        (33.625, d20, None),  # 20
        (0.0, 1.7, 1.51633),
        (0.0, d22, None),  # 22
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

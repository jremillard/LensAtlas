"""Zoom lens, 5 elements, 3.5 to 12.7 mm, f/3.11 to 5.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (17.60255, 5.91156, 0.052883),
    2: (4.39471, 9.10356, 0.052818),
    3: (0.06142, 12.90356, 0.05275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.91, 0.00026564, -2.3817e-06, -1.0604e-07, 1.8327e-09),
    5: (-2.2552, 0.0043308, -0.00011318, 3.9928e-06, 4.222e-08),
    6: (6.062, -3.3172e-05, 8.4789e-05, 1.7734e-06, -1.8999e-06),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (101.1102, 0.912, 1.85135),  # 1
        (4.2784, 2.112, None),
        (9.4772, 2.0, 1.808095),
        (49.5757, d4, None),
        (3.4894, 1.8, 1.58913),  # 5
        (-32.6621, 0.3, None),
        (8.7985, 0.84, 1.84666),
        (2.9115, 0.5, None),
        (7.9621, 1.1, 1.548141),
        (-22.8424, d10, None),  # 10
        (0.0, 0.4, 1.54437),
        (0.0, 0.365, None),
        (0.0, 0.4, 1.51633),
        (0.0, d14, None),  # 14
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

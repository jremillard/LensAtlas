"""Fast two-group zoom lens for day and night cameras, 2.89-13.71 mm, f/1.38, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

POSITIONS = {  # d8, d17
    1: (35.54, 4.6),
    2: (3.48, 18.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.5733, 1.9034e-05, 2.3758e-08, 7.2354e-09, -4.5433e-10),
    10: (0.7161, 0.00022112, -1.2411e-06, 5.0344e-08, -1.0831e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (25.31, 1.0, 1.816),  # 1
        (10.85, 1.87, None),
        (17.21, 0.9, 1.8348),
        (7.82, 4.65, None),
        (-22.36, 0.9, 1.71299),  # 5
        (42.97, 0.1, None),
        (19.1, 2.55, 1.84665),
        (-646.83, d8, None),
        (10.72, 3.76, 1.56867),
        (-44.54, 0.1, None),  # 10
        (19.59, 0.8, 1.84665),
        (9.18, 4.76, 1.56907),
        (-14.66, 0.1, None),
        (10.26, 0.8, 1.60562),
        (6.0, 2.0, None),  # 15
        (0.0, 5.0, 1.5168),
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
print(json.dumps(out))

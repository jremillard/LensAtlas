"""Zoom lens, 10 elements, 21.5 to 34.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (37.28, 36.76),
    2: (15.27, 50.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.7e-05, -4.521e-10, -3.719e-14, 3.4e-13),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (64.919, 2.4, 1.78797),  # 1
        (20.92, 6.0, None),
        (33.477, 2.0, 1.49108),
        (20.822, 6.0, None),
        (54.472, 3.0, 1.72825),  # 5
        (88.146, d6, None),
        (66.935, 1.8, 1.6727),
        (-90.139, 1.0, None),
        (0.0, 2.0, None),
        (29.859, 4.5, 1.62588),  # 10
        (-17.539, 1.0, 1.79668),
        (34.344, 0.1, None),
        (22.33, 9.5, 1.54739),
        (-25.976, 2.0, None),
        (-33.725, 1.5, 1.80518),  # 15
        (23.194, 2.0, None),
        (-53.782, 3.5, 1.50137),
        (-18.255, 0.4, None),
        (35.814, 3.5, 1.5186),
        (-700.199, d20, None),  # 20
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

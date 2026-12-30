"""Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (15.6352, 8.11),
    2: (8.153, 26.3),
    3: (3.2397, 52.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.5417, -0.00024341, 8.2272e-08, 6.586e-09, 9.8647e-12),
    2: (-11.0283, -0.00020934, 6.6351e-07, 1.0169e-09, 3.9174e-11),
    11: (0.0, 2.6712e-05, 3.3523e-08, 1.1775e-09, 6.3124e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-577.2554, 1.661, 1.5254),  # 1
        (-299.4361, 5.063, None),
        (-62.6196, 1.68, 1.7495),
        (45.3765, 3.265, 1.51633),
        (-24.3885, 0.65, None),  # 5
        (78.4443, 3.07, 1.50378),
        (-25.3373, 1.149, None),
        (0.0, d8, None),
        (-38.3705, 4.024, 1.60342),
        (-18.3614, 4.474, None),  # 10
        (-12.8237, 1.506, 1.741),
        (-393.7515, d12, None),  # 12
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

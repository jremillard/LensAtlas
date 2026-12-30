"""Zoom lens, 9 elements, 36 to 68 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (41.0, 1.0, 37.849185),
    2: (17.67, 8.34, 37.905204),
    3: (1.8, 17.77, 37.996138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 1.0317e-06, -2.2632e-09, 1.2723e-12),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (69.093, 1.8, 1.79952),  # 1
        (25.618, 8.85, None),
        (2872.647, 1.7, 1.7725),
        (128.742, 0.1, None),
        (34.091, 4.52, 1.80518),  # 5
        (58.975, 0.2, 1.58921),
        (58.975, d7, None),
        (36.49, 3.73, 1.7725),
        (-293.149, 2.7, None),
        (25.382, 3.66, 1.7725),  # 10
        (189.788, 0.69, None),
        (-160.084, 6.87, 1.80518),
        (17.72, 6.02, None),
        (987.761, 2.58, 1.62588),
        (-36.915, d15, None),  # 15
        (-180.493, 1.5, 1.58913),
        (-434.076, d17, None),  # 17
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

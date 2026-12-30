"""Zoom lens, 9 elements, 36.2 to 68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (41.0, 1.5, 38.56801),
    2: (18.0, 9.18, 38.562198),
    3: (2.03, 19.2, 38.550323),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 2.2413e-07, -3.214e-09, 7.5129e-13),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (61.738, 1.85, 1.79952),  # 1
        (24.613, 9.53, None),
        (-400.662, 1.75, 1.7725),
        (147.834, 0.1, None),
        (39.374, 4.48, 1.80518),  # 5
        (84.698, 0.2, 1.58921),
        (84.698, d7, None),
        (51.342, 4.61, 1.7725),
        (-206.967, 2.7, None),
        (27.516, 6.03, 1.7725),  # 10
        (-359.81, 0.77, None),
        (-101.819, 7.0, 1.80518),
        (19.739, 6.22, None),
        (-914.731, 3.28, 1.62588),
        (-34.321, d15, None),  # 15
        (-35.0, 1.7, 1.58913),
        (-39.055, d17, None),  # 17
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

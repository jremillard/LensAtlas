"""Zoom lens, 9 elements, 1 to 3 mm, f/2.202 to 3.567. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (2.97679, 0.42852, 0.38473),
    2: (1.29485, 1.20648, 0.38476),
    3: (0.28568, 2.60679, 0.38485),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -0.0475934, -0.00666061, 0.0295222),
    17: (0.0, 0.0754543, -0.0368093, 0.0546038),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3.1167, 0.1857, 1.86994),  # 1
        (1.3558, 0.4262, None),
        (-7.0527, 0.1571, 1.48749),
        (2.185, 0.0071, None),
        (1.718, 0.368, 1.86074),  # 5
        (3.2356, d6, None),
        (0.0, 0.1428, None),
        (1.5457, 0.3405, 1.86994),
        (23.9136, 0.0071, None),
        (1.0356, 0.3416, 1.49782),  # 10
        (2.6302, 0.0607, None),
        (-49.2184, 0.2256, 1.86074),
        (0.8474, 0.4891, None),
        (1.5428, 0.3456, 1.79668),
        (24.5336, d15, None),  # 15
        (-22.6776, 0.282, 1.79668),
        (-2.9258, 0.1428, None),
        (0.0, 0.5471, 1.5168),
        (0.0, d19, None),  # 19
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

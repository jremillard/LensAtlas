"""Zoom lens, 13 elements, 1 to 9.07 mm, f/1.85 to 2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d27
    1: (0.163, 3.295, 1.337, 0.29, 0.452668),
    2: (2.309, 1.149, 0.445, 1.182, 0.451659),
    3: (3.313, 0.145, 1.333, 0.294, 0.452707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (1.90068, -0.0268514, -0.0018499, 0.00219751, -0.000709103),
    19: (-0.444054, -0.00532129, -0.00430771, 0.000165972, 0.00300693),
    20: (1.440071, -0.024763, -0.00941675, 0.00381926, -0.00365922),
    21: (0.0, 0.0083737, 0.00172757, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d15, d17, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (15.5497, 0.145, 1.92286),  # 1
        (5.2554, 0.594, 1.755),
        (-35.5258, 0.036, None),
        (4.1675, 0.35, 1.835),
        (13.2312, d5, None),  # 5
        (13.2312, 0.073, 1.883),
        (1.6464, 0.316, None),
        (-1.7372, 0.073, 1.835),
        (2.0883, 0.336, 1.92286),
        (-10.6137, d10, None),  # 10
        (0.0, 0.309, None),
        (4.5831, 0.799, 1.883),
        (-3.0345, 0.082, None),
        (-2.3375, 0.073, 1.84666),
        (-13.1923, d15, None),  # 15
        (4.3011, 0.437, 1.48749),
        (-2.5447, d17, None),
        (-6.3905, 0.163, 1.6935),
        (2.1222, 0.234, None),
        (2.2351, 0.561, 1.7725),  # 20
        (-5.4255, 0.405, None),
        (-37.9247, 0.091, 1.92286),
        (4.5382, 0.218, None),
        (4.2752, 0.358, 1.48749),
        (-4.197, 0.857, None),  # 25
        (0.0, 0.372, 1.5168),
        (0.0, d27, None),  # 27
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

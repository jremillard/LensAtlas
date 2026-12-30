"""Zoom lens, 6 elements, 38.9 to 90.501 mm, f/4.36 to 10.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (10.3793, 8.589153),
    2: (5.7048, 21.386878),
    3: (1.2745, 49.60467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.2295, -0.00018514, 1.5776e-07, 4.7748e-08, -6.964e-10),
    2: (0.0, -0.00020493, 5.3847e-06, -5.5169e-08, 8.309e-11),
    3: (0.0, -0.00016589, 5.3293e-06, -1.2454e-07, 8.1412e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -0.00010209, 3.928e-06, -3.7759e-07, 9.6845e-09),
    10: (-32.479, -0.00012968, 6.2041e-06, -6.3178e-08, 2.505e-10),
    11: (0.0, 0.0001121, 1.2916e-06, 1.0579e-08, -1.5846e-10),
    12: (0.0, 9.0402e-05, 1.1654e-06, -8.6752e-09, 1.79e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-25.4248, 1.8, 1.57099),  # 1
        (-44.8648, 0.1, None),
        (13.3993, 4.1677, 1.497),
        (-14.6629, 0.1, None),
        (150.2542, 3.0, 1.741),  # 5
        (9.5818, 1.5, None),
        (0.0, 1.4, None),
        (28.665, 4.0, 1.497),
        (-19.3307, d9, None),
        (-25.103, 2.55, 1.84666),  # 10
        (-16.178, 3.5204, None),
        (-9.8112, 1.0, 1.804),
        (-59.2098, d13, None),  # 13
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

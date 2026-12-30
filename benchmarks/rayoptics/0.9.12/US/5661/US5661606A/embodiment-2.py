"""Zoom lens, 7 elements, 1 to 2.7733 mm, f/3.58 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (1.3404, 0.0511, 1.4712),
    2: (0.3054, 0.2612, 2.1015),
    3: (0.0325, 0.4149, 2.5625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 0.13141, 0.30019, -0.54953, 1.4001),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (2.6074, 0.0648, 1.86994),  # 1
        (0.7646, 0.1619, None),
        (1.726, 0.0648, 1.77279),
        (0.8736, 0.1307, None),
        (1.0055, 0.1619, 1.80458),  # 5
        (2.7768, d6, None),
        (0.8195, 0.1215, 1.58913),
        (3.9093, 0.0405, None),
        (0.0, 0.0081, None),
        (0.7632, 0.1336, 1.61272),  # 10
        (9.461, 0.0567, None),
        (-3.2276, 0.2389, 1.79504),
        (0.5282, 0.0445, None),
        (0.9144, 0.1215, 1.60342),
        (-1.6342, d15, None),  # 15
        (0.0, d16, None),  # 16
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

"""Zoom lens, 14 elements, 24.5 to 48.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d26
    1: (27.6927, 1.0, 14.3618, 37.9994),
    2: (12.0623, 8.2989, 8.6361, 41.5185),
    3: (1.0, 15.7039, 2.8473, 48.1486),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.678e-06, 8.151e-09, -9.374e-12, 2.668e-14),
}  # fmt: skip


def rows(d6, d11, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (251.7097, 1.7, 1.7481),  # 1
        (25.3387, 7.3, None),
        (59.1496, 3.0, 1.6968),
        (38.5055, 4.597, None),
        (62.688, 4.538, 1.86074),  # 5
        (181.1265, d6, None),
        (65.0169, 1.7, 1.84666),
        (25.7899, 8.325, 1.5168),
        (-126.0725, 0.1, None),
        (34.2492, 5.599, 1.72),  # 10
        (551.9646, d11, None),
        (0.0, 2.5, None),
        (-43.604, 1.7, 1.744),
        (537.99, 2.392, None),
        (-1000.0, 4.915, 1.80458),  # 15
        (-25.8752, 1.7, 1.717),
        (115.0743, d17, None),
        (4680.4013, 5.643, 1.7335),
        (-36.0083, 0.1, None),
        (68.3184, 5.719, 1.6516),  # 20
        (-73.455, 2.813, None),
        (-39.8504, 1.7, 1.79504),
        (-79.4825, 0.1, None),
        (-548.0632, 6.505, 1.62041),
        (-29.7507, 1.7, 1.86074),  # 25
        (-418.2519, d26, None),  # 26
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

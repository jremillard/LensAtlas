"""Zoom lens, 9 elements, 16.5 to 48.508 mm, f/3.55 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (24.65, 1.633, 2.811, 18.476),
    2: (10.754, 2.58, 11.016, 18.136),
    3: (0.5, 3.206, 20.775, 29.427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.72903e-05, 3.12806e-07, -1.62631e-09, 2.98365e-12),
    4: (0.0, -3.50497e-05, 2.20597e-07, -1.4052e-09, -1.12369e-12),
    7: (0.0, -1.876e-05, -2.86071e-07, 1.40639e-08, -2.39214e-10),
    8: (0.0, 4.24345e-05, -1.34908e-07, 1.02746e-08, -2.2679e-10),
    15: (0.0, 6.41462e-05, -3.96609e-06, 1.46384e-07, -2.30636e-09),
    16: (0.0, 9.43203e-05, -4.13263e-06, 1.49624e-07, -2.56402e-09),
    18: (0.0, -2.88243e-06, -3.06502e-08, 7.74928e-11, -2.57697e-13),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (49.588, 1.0, 1.80401),  # 1
        (12.765, 8.704, None),
        (-450.0, 1.62, 1.69012),
        (63.899, 0.959, None),
        (42.758, 3.39, 1.84667),  # 5
        (198.647, d6, None),
        (13.387, 3.22, 1.58916),
        (-170.889, 2.724, None),
        (0.0, 0.8, None),
        (47.254, 0.6, 1.72),  # 10
        (8.331, 5.07, 1.497),
        (-23.148, 0.8, None),
        (25.881, 1.49, 1.48749),
        (136.467, d14, None),
        (-104.952, 1.2, 1.7432),  # 15
        (15.985, d16, None),
        (-39.54, 2.0, 1.72903),
        (-26.799, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, 0.558, None),  # 20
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))

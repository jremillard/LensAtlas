"""Wide-angle lens, 14 elements, 20.43 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d20, d22, d25
    1: (1e10, 3.3105, 1.5974, 38.1052),
    2: (183.325, 1.106, 1.4814, 40.4905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 2.149e-05, -4.244e-09, 5.386e-10, -2.685e-12),
}  # fmt: skip


def rows(d20, d22, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (40.829, 5.35, 1.48749),  # 1
        (134.005, 0.1, None),
        (25.199, 1.5, 1.79504),
        (10.862, 5.35, None),
        (38.806, 1.3, 1.67025),  # 5
        (12.467, 3.2, None),
        (262.298, 2.15, 1.80458),
        (-100.528, 0.55, None),
        (-375.086, 1.4, 1.7481),
        (13.868, 5.35, 1.6727),  # 10
        (-51.061, 0.1, None),
        (41.413, 3.5, 1.6727),
        (602.176, 1.1, None),
        (-27.056, 3.4, 1.59507),
        (-15.804, 2.7, None),  # 15
        (-38.208, 3.75, 1.78797),
        (-16.474, 1.2, 1.7847),
        (103.533, 1.05, None),
        (152.349, 3.2, 1.50137),
        (-20.336, d20, None),  # 20
        (-80.0, 1.8, 1.49108),
        (-80.001, d22, None),
        (-83.42, 6.0, 1.6968),
        (-14.454, 1.6, 1.71736),
        (-27.124, d25, None),  # 25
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))

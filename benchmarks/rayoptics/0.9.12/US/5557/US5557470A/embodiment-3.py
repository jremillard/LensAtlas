"""Zoom lens, 14 elements, 36 to 103.125 mm, f/3.61 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d24
    1: (2.3535, 15.2403, 5.8628, 44.253273),
    2: (13.2695, 8.3932, 3.8932, 56.779947),
    3: (22.6872, 3.3461, 1.3337, 67.586702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.076e-07, -3.311e-08, 1.608e-10, -3.345e-13),
}  # fmt: skip


def rows(d5, d12, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (131.116, 2.125, 1.86074),  # 1
        (54.34, 8.75, 1.51823),
        (-120.729, 0.125, None),
        (47.605, 4.625, 1.77279),
        (97.625, d5, None),  # 5
        (54.092, 1.5, 1.7481),
        (15.608, 5.5, None),
        (-21.638, 1.25, 1.7481),
        (33.928, 2.625, 1.86074),
        (-1704.216, 0.125, None),  # 10
        (37.849, 1.875, 1.80458),
        (65.208, d12, None),
        (63.467, 5.5, 1.64),
        (-14.767, 1.25, 1.80411),
        (-48.912, d15, None),  # 15
        (18.342, 6.125, 1.50137),
        (-36.61, 3.0, 1.79631),
        (48.315, 5.125, None),
        (102.009, 4.875, 1.65844),
        (-30.372, 0.125, None),  # 20
        (98.869, 3.375, 1.62041),
        (-48.085, 3.25, None),
        (-16.963, 1.25, 1.80384),
        (-75.942, d24, None),  # 24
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

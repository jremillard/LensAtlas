"""Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.5 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (1.0202, 15.30818, 8.76585, 4.01583, 2.371787),
    2: (12.17258, 4.1558, 2.98255, 9.79913, 2.371526),
    3: (15.26467, 1.06371, 10.66236, 2.11932, 2.371517),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.5, 3.7671e-06, 0.0),
    7: (-1.7125, 0.0016207, -2.2989e-05),
    13: (-0.3382, -0.00033048, 0.0),
    22: (-100.0, -0.00027318, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (26.2824, 1.4, 1.92286),  # 1
        (21.0438, 5.9, 1.4565),
        (228.8413, 0.1, None),
        (17.1969, 5.3, 1.45457),
        (384.2679, d5, None),  # 5
        (-48.0949, 1.0, 1.85135),
        (4.3298, 2.2, None),
        (67.237, 1.0, 1.883),
        (14.7215, 0.6, None),
        (10.4892, 1.5, 1.94595),  # 10
        (35.3651, d11, None),
        (0.0, 0.3, None),
        (5.3545, 2.1, 1.51428),
        (20.6091, 0.9, None),
        (22.0033, 1.0, 1.83481),  # 15
        (6.1272, 0.4, None),
        (10.2439, 1.8, 1.456),
        (-9.5325, 0.0, None),
        (0.0, d19, None),
        (9.9547, 1.0, 2.00069),  # 20
        (6.7749, 2.6, 1.45559),
        (-50.2288, d22, None),
        (0.0, 0.9, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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

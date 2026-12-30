"""Camera lens, 14 elements, 18.418 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d18, d24
    1: (1e10, 3.469, 38.036),
    2: (198.667, 1.409, 40.096),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 5.877e-05, 2.207e-07, -1.418e-09, 5.051e-12),
    21: (0.0, 5.877e-05, 2.207e-07, -1.418e-09, 5.051e-12),
}  # fmt: skip


def rows(d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (48.468, 1.5, 1.79668),  # 1
        (25.408, 4.5, None),
        (36.586, 7.0, 1.6516),
        (307.778, 0.1, None),
        (21.467, 1.0, 1.79668),  # 5
        (13.177, 3.9, None),
        (26.377, 1.0, 1.62041),
        (13.648, 2.5, None),
        (39.31, 1.0, 1.62041),
        (10.376, 4.5, 1.59507),  # 10
        (13.044, 1.2, None),
        (28.874, 11.0, 1.69911),
        (-21.448, 2.35, None),
        (-26.846, 4.5, 1.64831),
        (-14.715, 1.2, 1.86074),  # 15
        (94.602, 0.4, None),
        (77.278, 3.4, 1.66755),
        (-14.604, d18, None),
        (-23.607, 1.48, 1.50137),
        (-26.397, 0.02, 1.49712),  # 20
        (-26.397, 0.7, None),
        (-27.534, 5.3, 1.59319),
        (-12.276, 1.4, 1.86074),
        (-15.246, d24, None),  # 24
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

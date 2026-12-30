"""Wide-angle lens, 12 elements, 18.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (1e10, 10.939, 4.902),
    2: (149.37, 11.91, 3.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.185e-05, -6.02e-08, -1.018e-10, -1.129e-12),
    21: (0.0, 3.628e-05, 1.797e-07, 8.524e-11, 0.0),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (30.132, 1.3, 1.7725),  # 1
        (15.858, 5.666, None),
        (30.134, 1.2, 1.804),
        (16.142, 0.2, 1.527),
        (13.143, 5.107, None),  # 5
        (46.067, 3.989, 1.64769),
        (-176.974, 0.2, None),
        (76.359, 1.3, 1.72916),
        (16.482, d9, None),
        (28.649, 7.0, 1.62004),  # 10
        (-31.272, 1.5, 1.804),
        (157.074, 0.2, None),
        (25.092, 5.0, 1.51742),
        (-40.407, d14, None),
        (38.435, 4.334, 1.48749),  # 15
        (-16.753, 1.4, 1.84666),
        (-41.279, 4.318, None),
        (-913.378, 1.3, 1.834),
        (23.412, 0.407, None),
        (29.213, 2.906, 1.58636),  # 20
        (-38.108, 36.401486, None),  # 21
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

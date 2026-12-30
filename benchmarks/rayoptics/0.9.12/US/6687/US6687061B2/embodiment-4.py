"""Wide-angle lens, 12 elements, 18.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (1e10, 8.969, 2.39),
    2: (157.81, 9.83, 1.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.075e-05, -1.138e-07, -5.587e-10, -2.823e-12),
    21: (0.0, 3.891e-05, 2.605e-07, 2.317e-10, 0.0),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (29.578, 1.3, 1.7725),  # 1
        (13.764, 4.892, None),
        (25.291, 1.2, 1.804),
        (14.414, 0.2, 1.527),
        (11.542, 3.867, None),  # 5
        (27.533, 3.289, 1.65632),
        (-669.297, 0.2, None),
        (69.825, 1.3, 1.72916),
        (15.016, d9, None),
        (27.328, 7.0, 1.62004),  # 10
        (-28.446, 1.5, 1.804),
        (205.397, 0.2, None),
        (23.242, 5.0, 1.51742),
        (-33.121, d14, None),
        (40.798, 4.865, 1.48749),  # 15
        (-16.31, 1.4, 1.84666),
        (-41.713, 2.906, None),
        (-408.606, 1.949, 1.834),
        (22.117, 0.484, None),
        (34.073, 2.595, 1.58636),  # 20
        (-27.465, 36.401666, None),  # 21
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

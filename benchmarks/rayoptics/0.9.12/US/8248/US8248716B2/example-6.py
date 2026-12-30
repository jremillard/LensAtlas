"""Camera lens, 11 elements, 12.284 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d20, d22
    1: (1e10, 3.48469, 15.406524),
    2: (139.09, 1.52603, 17.365124),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00015994, -1.1162e-06, 5.9731e-09, -4.8178e-12, 0.0),
    4: (0.0, 0.00013056, -6.6759e-07, -3.3742e-09, 6.3499e-11, 0.0),
    19: (0.0, -4.3195e-05, 6.1923e-07, 2.9149e-08, -3.7518e-10, 0.0),
    20: (0.0, 8.1887e-05, 7.9579e-07, 3.024e-08, -3.0483e-10, 4.3914e-13),
    21: (0.0, -0.00011919, 7.1991e-07, 1.1393e-09, -3.0161e-11, 0.0),
    22: (0.0, -0.00014658, 6.8761e-07, 4.7438e-09, -3.9115e-11, 0.0),
}  # fmt: skip


def rows(d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (23.888, 1.3, 1.804),  # 1
        (13.3, 2.701, None),
        (30.475, 1.3, 1.497),
        (13.514, 3.4, None),
        (26.549, 3.172, 1.84666),  # 5
        (-290.74, 0.645, None),
        (-54.653, 1.2, 1.48749),
        (12.835, 3.088, None),
        (318.454, 1.5, 1.84666),
        (37.885, 0.1, None),  # 10
        (12.537, 4.305, 1.83481),
        (-23.549, 1.2, 1.84666),
        (-73.992, 4.623, None),
        (0.0, 2.481, None),
        (-7.009, 0.7, 1.84666),  # 15
        (-22.317, 0.1, None),
        (46.601, 4.766, 1.741),
        (-12.635, 0.1, None),
        (-15.255, 2.7, 1.80139),
        (-11.663, d20, None),  # 20
        (26.342, 2.634, 1.58913),
        (85.0, d22, None),  # 22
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

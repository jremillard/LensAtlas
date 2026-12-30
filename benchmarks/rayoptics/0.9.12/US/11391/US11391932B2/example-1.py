"""Zoom lens, 19 elements, 4.54 to 177.69 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d16, d17, d27, d30, d33
    1: (0.65, 47.8, 8.81, 2.59, 2.8, 5.389533),
    2: (38.37, 10.08, 1.97, 8.92, 3.3, 5.405807),
    3: (46.65, 1.8, 1.4, 2.59, 10.21, 5.38238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.54971, 8.21141e-06, 2.35233e-07, -5.1804e-09, -1.59477e-11),
    21: (0.0, 6.67068e-05, 3.99007e-07, -2.09172e-08, 1.38784e-10),
}  # fmt: skip


def rows(d8, d16, d17, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (93.25, 1.5, 1.804),  # 1
        (40.879, 6.15, 1.497),
        (4200.432, 0.15, None),
        (90.429, 1.33, 1.6968),
        (36.312, 5.57, 1.497),  # 5
        (628.261, 0.15, None),
        (35.796, 5.55, 1.497),
        (2935.412, d8, None),
        (95.409, 0.72, 1.804),
        (8.413, 3.47, None),  # 10
        (-183.818, 0.52, 1.804),
        (16.613, 2.66, None),
        (-17.705, 0.51, 1.6968),
        (1253.653, 0.1, None),
        (29.655, 2.83, 1.85478),  # 15
        (-28.524, d16, None),
        (0.0, d17, None),
        (14.765, 5.69, 1.497),
        (71.159, 3.82, None),
        (13.634, 4.5, 1.58313),  # 20
        (144.547, 0.62, None),
        (-95.266, 0.6, 1.74951),
        (9.767, 4.47, 1.497),
        (-49.499, 0.15, None),
        (18.599, 3.4, 1.497),  # 25
        (-12.875, 0.5, 1.6968),
        (-41.065, d27, None),
        (-611.566, 1.37, 1.95906),
        (-11.884, 0.5, 1.91082),
        (8.236, d30, None),  # 30
        (11.415, 4.04, 1.60311),
        (-8.584, 0.5, 1.84666),
        (-14.531, d33, None),  # 33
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

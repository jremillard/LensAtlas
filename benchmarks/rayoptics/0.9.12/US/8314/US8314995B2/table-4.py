"""Zoom lens, 6 elements, 2.95 to 11.39 mm, f/3.2 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.15  # no value depends on it

POSITIONS = {  # d8, d12, d14
    1: (10.88, 2.0, 2.77),
    2: (5.391, 8.563, 1.696),
    3: (0.199, 0.989, 14.463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0028425, -0.00027013, 4.9873e-06, 0.0),
    2: (0.0, 0.0027725, -0.00014302, -3.7984e-05, 0.0),
    8: (0.0, -0.00025452, -7.3739e-06, 6.9607e-06, -1.2672e-08),
    9: (0.0, -0.0015592, -0.00038011, 1.7849e-05, -1.2437e-05),
    10: (0.0, 0.0041708, -0.0028085, 0.00041006, -3.0827e-05),
    11: (0.0, 0.0006976, -0.0064036, 0.0010621, -5.3964e-05),
    12: (0.0, -9.6122e-05, -0.004336, 0.00091194, -4.6606e-05),
    13: (0.0, -0.0026258, 0.00048003, -0.00011786, 5.9884e-06),
    14: (0.0, -0.0023044, 0.00024073, -5.5911e-05, 1.5908e-06),
}  # fmt: skip


def rows(d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (12.92, 0.5, 1.7725),  # 1
        (3.662, 1.604, None),
        (0.0, 5.0, 1.744),
        (0.0, 0.1, None),
        (-45.32, 0.5, 1.6968),  # 5
        (7.172, 0.05, None),
        (6.27, 1.228, 1.60641),
        (173.378, d8, None),
        (4.261, 2.951, 1.497),
        (-5.481, 0.738, None),  # 10
        (40.381, 0.555, 1.60641),
        (4.664, d12, None),
        (0.0, 1.026, 1.54358),
        (-13.486, d14, None),
        (0.0, 4.0, 1.744),  # 15
        (0.0, 0.2, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.2, None),  # 18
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

"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d30
    1: (1.5, 6.4908, 46.896, 29.266, 38.138905),
    2: (24.5154, 10.8471, 19.3483, 10.7209, 63.407215),
    3: (46.2698, 11.8471, 8.3455, 4.3761, 71.287204),
    4: (54.0949, 12.8537, 1.75, 1.4799, 71.948045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (10.0, 4.8957e-07, -1.1938e-09, 2.0657e-12, -1.3126e-15),
    21: (-0.4296, -4.7924e-06, -2.5779e-09, -6.2679e-13, -6.4833e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (137.7212, 1.5, 1.84666),  # 1
        (79.9973, 1.0, None),
        (78.6874, 11.1, 1.59319),
        (-562.2914, 0.1, None),
        (76.4641, 5.0, 1.6516),  # 5
        (166.1102, d6, None),
        (277.8458, 1.2, 1.7945),
        (32.3112, 6.95, None),
        (-408.4269, 0.9, 1.835),
        (49.5012, 4.3, 1.84666),  # 10
        (0.0, d11, None),
        (-52.3364, 1.0, 1.6516),
        (47.9742, 3.4, 1.84666),
        (186.2512, d14, None),
        (0.0, 0.7, None),  # 15
        (75.418, 3.3, 1.59319),
        (0.0, 0.1, None),
        (66.9041, 7.45, 1.603),
        (-49.662, 1.0, 1.834),
        (649.2389, d20, None),  # 20
        (78.1592, 3.4, 1.7433),
        (-204.6816, 9.4, None),
        (92.9839, 9.9, 1.49782),
        (-39.5173, 0.1, None),
        (208.4392, 1.0, 1.80518),  # 25
        (29.301, 6.75, None),
        (88.3424, 3.5, 1.84666),
        (-209.221, 3.85, None),
        (-44.963, 1.0, 1.8042),
        (-82.8618, d30, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))

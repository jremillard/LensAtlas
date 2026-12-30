"""Zoom lens, 9 elements, 25.2001 to 66.5007 mm, f/4.1 to 7.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14, d18
    1: (2.6525, 2.2903, 6.3018, 7.3825),
    2: (6.0056, 1.6467, 3.0283, 17.7782),
    3: (9.9292, 0.9749, 1.7553, 25.4696),
    4: (14.5172, 0.4, 0.6, 35.2332),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.4545e-05, 7.209e-07, -5.6478e-08, 1.1608e-09),
    14: (0.0, 0.00023931, 1.0889e-06, -2.4407e-08, 2.6165e-10),
    15: (-0.2271, 0.0001334, 1.7026e-06, -3.3442e-08, 6.8392e-11),
    16: (0.0, 4.2502e-05, 2.1853e-06, -1.5369e-08, -1.1296e-10),
}  # fmt: skip


def rows(d4, d8, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-191.8003, 0.9, 1.84666),  # 1
        (173.9809, 0.1, None),
        (28.873, 2.15, 1.5168),
        (-350.764, d4, None),
        (-21.259, 0.8, 1.7433),  # 5
        (13.1632, 0.4, None),
        (12.7103, 1.5, 1.80518),
        (28.4844, d8, None),
        (0.0, 0.85, None),
        (13.6986, 1.1, 1.84666),  # 10
        (8.6695, 3.7, 1.755),
        (68.009, 0.9, None),
        (18.312, 3.3, 1.5168),
        (-23.2702, d14, None),
        (-49.3211, 3.2, 1.68893),  # 15
        (-32.8496, 4.35, None),
        (-9.7623, 1.0, 1.755),
        (-58.5399, d18, None),  # 18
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

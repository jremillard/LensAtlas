"""Zoom lens, 19 elements, 14.4 to 27.4 mm, f/2.9 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.72  # no value depends on it

POSITIONS = {  # d11, d18, d19, d24, d33
    1: (35.243, 2.0, 2.445, 17.965, 38.131371),
    2: (24.867, 5.397, 4.222, 13.782, 40.53652),
    3: (1.7, 15.138, 2.415, 1.9, 54.226804),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.9527, 2.13716e-06, 1.80496e-09, 2.3569e-12),
    7: (-1.5149, 6.13782e-06, -1.61401e-09, 0.0),
    33: (-4.0, 1.14512e-05, 1.10533e-08, 0.0),
}  # fmt: skip


def rows(d11, d18, d19, d24, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (57.0, 3.0, 1.804),  # 1
        (33.5, 8.0, None),
        (44.32444, 2.8, 1.74389),
        (20.56616, 14.0, None),
        (116.70614, 1.9, 1.741),  # 5
        (42.67501, 0.2, 1.56093),
        (44.45109, 10.915, None),
        (-78.51969, 2.0, 1.59319),
        (192.14467, 1.855, None),
        (66.4624, 5.433, 1.90265),  # 10
        (-1079.1854, d11, None),
        (98.22853, 1.15, 1.816),
        (30.82561, 4.765, 1.48749),
        (-209.88034, 0.2, None),
        (65.38068, 2.237, 1.7725),  # 15
        (219.70389, 9.164, None),
        (432.6692, 2.537, 1.59349),
        (-77.14457, d18, None),
        (0.0, d19, None),
        (-92.08988, 1.15, 1.59349),  # 20
        (-1802.188, 2.5, None),
        (-92.45942, 1.15, 1.6968),
        (89.65294, 2.196, 1.902),
        (1874.5551, d24, None),
        (30.0, 4.0, 1.741),  # 25
        (22.20799, 5.69, 1.49782),
        (150.16612, 0.4, None),
        (31.6609, 1.15, 1.816),
        (19.23435, 8.997, 1.55332),
        (-57.96347, 0.2, None),  # 30
        (-193.93343, 1.15, 1.90265),
        (26.06045, 6.185, 1.59319),
        (-93.12648, d33, None),  # 33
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

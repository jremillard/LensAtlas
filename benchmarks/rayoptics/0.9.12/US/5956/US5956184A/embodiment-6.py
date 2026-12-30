"""Camera lens, 22 elements, 29 to 294 mm, f/3.59 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d23, d31, d37
    1: (0.82109, 30.8531, 8.57436, 16.25105, 2.98313, 46.366605),
    2: (19.75324, 16.96953, 11.09865, 11.20248, 3.83166, 68.236618),
    3: (69.18893, 1.5526, 9.55104, 10.39095, 5.81904, 107.015028),
    4: (90.23184, 1.04952, 23.47615, 1.34926, 0.97352, 137.786718),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (3.1235, -2.024e-07, 2.3129e-06, 1.5669e-07, -1.6793e-09, -1.6378e-10, 3.5002e-12, 0.0, 2.6688e-14),
}  # fmt: skip


def rows(d5, d14, d20, d23, d31, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (136.138, 2.5, 1.834),  # 1
        (79.2745, 9.2, 1.49782),
        (738.5144, 0.15, None),
        (87.4761, 7.8, 1.49782),
        (1222.3469, d5, None),  # 5
        (99.042, 1.8, 1.840421),
        (22.2295, 7.5, None),
        (-66.1104, 1.5, 1.840421),
        (44.8515, 2.6157, None),
        (40.7326, 6.0, 1.69911),  # 10
        (-45.4841, 2.0, None),
        (-24.0961, 1.5, 1.840421),
        (167.8363, 3.5, 1.71736),
        (-49.3957, d14, None),
        (0.0, 2.0, None),  # 15
        (241.7696, 4.5, 1.48749),
        (-46.132, 0.15, None),
        (36.2261, 8.5, 1.48749),
        (-42.1086, 1.7, 1.834),
        (-1528.2908, d20, None),  # 20
        (-100.7868, 5.0, 1.648311),
        (-31.1787, 1.6, 1.603001),
        (132.2303, d23, None),
        (625.5176, 1.8, 1.834),
        (44.5885, 8.0, 1.518601),  # 25
        (-48.5517, 0.1, None),
        (51.2229, 6.8, 1.603001),
        (-85.4353, 0.1, None),
        (73.4277, 6.0, 1.48749),
        (-61.6908, 2.0, 1.834),  # 30
        (-539.8333, d31, None),
        (-740.0834, 5.5, 1.625882),
        (-33.3134, 1.7, 1.796681),
        (65.6734, 6.0, None),
        (-39.5936, 1.7, 1.79631),  # 35
        (-57.2371, 4.0, 1.531721),
        (-32.7622, d37, None),  # 37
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

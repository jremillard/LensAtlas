"""Zoom lens, 17 elements, 1199.91 to 1700 mm, f/5.8 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d22, d30, d32
    1: (233.7516, 48.2579, 96.4065, 132.9231),
    2: (244.9509, 23.667, 109.7981, 132.9245),
    3: (253.3945, 2.8055, 122.216, 132.9261),
}


def rows(d15, d22, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (334.07, 29.0, 1.49782),  # 1
        (-697.105, 0.3, None),
        (272.401, 29.0, 1.49782),
        (-738.737, 5.4, None),
        (-622.569, 8.0, 1.7495),  # 5
        (755.386, 154.7133, None),
        (1509.901, 8.5, 1.80458),
        (-270.0, 4.9, 1.717),
        (211.997, 9.0, None),
        (-284.49, 10.52, 1.80458),  # 10
        (-114.043, 3.0, 1.80454),
        (664.955, 27.9834, None),
        (6972.539, 6.19, 1.7495),
        (404.029, 12.0, 1.49782),
        (-192.298, d15, None),  # 15
        (200.063, 7.25, 1.74),
        (-111.252, 2.88, 1.74443),
        (120.213, 6.26, None),
        (-162.834, 3.68, 1.78797),
        (586.778, 0.1, None),  # 20
        (56.717, 4.0, 1.6516),
        (55.892, d22, None),
        (93.044, 7.57, 1.64),
        (-258.116, 3.4, 1.79631),
        (98.248, 4.25, None),  # 25
        (272.13, 6.89, 1.48749),
        (-133.308, 4.25, None),
        (121.945, 4.85, 1.48749),
        (631.415, 50.0, None),
        (0.0, d30, None),  # 30
        (0.0, 2.0, 1.5168),
        (0.0, d32, None),  # 32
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

"""Zoom lens, 12 elements, 32.5 to 44 mm, f/2.5 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d11, d14, d19, d27
    1: (4.0, 0.5, 12.5, 4.5, 9.0, 0.574),
    2: (6.66, 2.44, 7.159, 9.441, 4.8, 0.574),
    3: (9.388, 4.312, 3.133, 12.867, 0.8, 0.574),
}


def rows(d6, d9, d11, d14, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (168.556, 4.7, 1.713),  # 1
        (-168.556, 0.2, None),
        (81.445, 2.0, 1.58913),
        (27.995, 15.2, None),
        (-29.718, 1.6, 1.58913),  # 5
        (153.249, d6, None),
        (-322.127, 6.0, 1.7725),
        (-25.133, 1.6, 1.71736),
        (-46.129, d9, None),
        (42.357, 4.8, 1.7725),  # 10
        (-225.222, d11, None),
        (0.0, 8.0, None),
        (-43.916, 1.5, 1.48749),
        (43.916, d14, None),
        (-1155.095, 6.0, 1.618),  # 15
        (-45.884, 1.6, 1.80518),
        (104.016, 3.0, None),
        (784.394, 7.2, 1.4931),
        (-34.259, d19, None),
        (93.617, 5.0, 1.5168),  # 20
        (-93.617, 0.3, None),
        (45.495, 4.6, 1.713),
        (117.54, 12.9, None),
        (0.0, 25.0, 1.5168),
        (0.0, 4.2, None),  # 25
        (0.0, 2.75, 1.50847),
        (0.0, d27, None),  # 27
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

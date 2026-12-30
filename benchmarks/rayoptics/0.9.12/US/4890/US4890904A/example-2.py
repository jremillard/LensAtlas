"""Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d30
    1: (1.1, 24.223, 12.702, 42.355324),
    2: (33.519, 3.007, 1.5, 87.962627),
}


def rows(d6, d13, d19, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (239.056, 2.4, 1.80518),  # 1
        (60.943, 1.986, None),
        (87.799, 6.9, 1.62041),
        (-446.232, 0.1, None),
        (52.263, 7.5, 1.6968),  # 5
        (-1539.288, d6, None),
        (253.696, 1.5, 1.83481),
        (24.231, 7.132, None),
        (-72.365, 1.5, 1.6968),
        (22.39, 5.8, 1.84666),  # 10
        (-204.482, 1.771, None),
        (-39.111, 1.5, 1.7725),
        (0.0, d13, None),
        (-14786.242, 3.9, 1.48749),
        (-46.931, 0.1, None),  # 15
        (33.73, 6.9, 1.48749),
        (-74.418, 1.251, None),
        (-43.973, 1.5, 1.834),
        (-1350.44, d19, None),
        (24.989, 7.5, 1.56873),  # 20
        (-1805.014, 0.5, None),
        (731.881, 1.5, 1.80518),
        (81.179, 4.267, None),
        (79.302, 1.5, 1.834),
        (19.901, 7.3, 1.54814),  # 25
        (-98.365, 0.4, None),
        (56.519, 3.468, 1.58144),
        (-5453.894, 8.743, None),
        (-17.153, 1.7, 1.7725),
        (-27.052, d30, None),  # 30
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
print(json.dumps(out))

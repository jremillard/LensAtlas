"""Zoom lens, 10 elements, 36.041 to 78.01 mm, f/3.6 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (10.3936, 10.044268),
    2: (4.9236, 27.929181),
    3: (1.5336, 51.92174),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (20.13, 2.95, 1.53172),  # 1
        (52.627, 1.1, None),
        (-28.096, 1.5, 1.80411),
        (62.451, 1.4, None),
        (-15.133, 2.0, 1.62588),  # 5
        (-22.829, 0.2, None),
        (65.465, 3.0, 1.7495),
        (-31.478, 0.2, None),
        (44.037, 4.0, 1.51823),
        (-10.414, 1.0, 1.86074),  # 10
        (-18.039, 2.43, None),
        (-74.663, 1.2, 1.7552),
        (-41.22, d13, None),
        (-36.421, 2.7, 1.80458),
        (-14.559, 1.66, None),  # 15
        (-12.447, 1.2, 1.834),
        (-46.535, 2.1, None),
        (-17.231, 1.3, 1.834),
        (-42.651, d19, None),  # 19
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

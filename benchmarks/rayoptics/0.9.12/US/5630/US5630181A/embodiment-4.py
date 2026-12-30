"""Zoom lens, 11 elements, 38.999 to 153.9623 mm, f/4.55 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1456, 4.3535, 2.5883, 17.114, 7.9514),
    2: (13.2084, 2.5478, 4.3939, 9.5066, 27.8832),
    3: (25.8788, 1.8932, 5.0485, 2.0194, 64.4781),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (53.7895, 4.291, 1.48749),  # 1
        (-43.149, 1.388, 1.84666),
        (-72.4661, d3, None),
        (-32.7666, 1.01, 1.835),
        (22.712, 1.01, None),  # 5
        (19.4978, 2.777, 1.80518),
        (-53.2461, 0.505, None),
        (-21.8572, 1.01, 1.835),
        (-953.9896, d9, None),
        (1262.136, 2.019, 1.48749),  # 10
        (-19.4641, d11, None),
        (0.0, 2.272, None),
        (25.8759, 4.418, 1.48749),
        (-11.8657, 1.262, 1.84666),
        (-21.49, d15, None),  # 15
        (-68.3213, 3.408, 1.84666),
        (-20.2172, 1.136, None),
        (-24.2361, 1.262, 1.835),
        (-173.3014, 4.544, None),
        (-13.8093, 1.515, 1.757),  # 20
        (-57.0356, d21, None),  # 21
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

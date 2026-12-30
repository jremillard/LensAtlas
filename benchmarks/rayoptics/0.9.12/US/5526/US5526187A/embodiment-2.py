"""Zoom lens, 10 elements, 28.997 to 74.972 mm, f/3.85 to 9.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (7.907, 8.001805),
    2: (2.53, 46.058273),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-23.817, 5.0, 1.755),  # 1
        (-33.186, 0.1, None),
        (308.62, 3.5, 1.63854),
        (-29.471, 3.0, None),
        (-20.063, 4.0, 1.835),  # 5
        (8.449, 3.0, 1.62374),
        (-40.387, 0.1, None),
        (19.836, 5.0, 1.51823),
        (-10.334, 5.0, 1.834),
        (-18.137, 0.1, None),  # 10
        (142.047, 2.4, 1.48749),
        (-19.752, d12, None),
        (-24.551, 1.6, 1.72825),
        (-16.228, 2.96, None),
        (-18.734, 1.3, 1.7725),  # 15
        (-62.166, 5.0, None),
        (-10.881, 1.0, 1.757),
        (-52.497, d18, None),  # 18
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

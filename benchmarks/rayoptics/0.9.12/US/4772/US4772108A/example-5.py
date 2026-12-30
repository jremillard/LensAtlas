"""Macro lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d15
    1: (1e10, 5.585, 72.148301),
    2: (119.801007, 44.037, 91.958677),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (80.98, 3.284, 1.58913),  # 1
        (40.997, 10.249, None),
        (71.953, 8.506, 1.7859),
        (-187.467, 18.672, None),
        (-51.121, 2.983, 1.57501),  # 5
        (114.182, 4.007, None),
        (-112.819, 2.983, 1.6668),
        (58.57, 8.432, 1.72916),
        (-51.878, 0.195, None),
        (196.453, 4.854, 1.713),  # 10
        (-95.716, d11, None),
        (-779.226, 3.253, 1.83481),
        (63.289, 21.278, None),
        (119.578, 12.849, 1.54072),
        (-98.551, d15, None),  # 15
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))

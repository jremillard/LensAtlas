"""Zoom lens, 7 elements, 1 to 1.6618 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14
    1: (0.9693, 1.0921),
    2: (0.0234, 1.4318),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (2.15763, 0.0374, 1.68893),  # 1
        (0.60114, 0.1591, None),
        (44.8368, 0.0281, 1.62041),
        (1.1906, 0.0047, None),
        (0.78579, 0.1404, 1.69895),  # 5
        (9.49502, d6, None),
        (0.65685, 0.0702, 1.6935),
        (21.5609, 0.0047, None),
        (0.52625, 0.0655, 1.6779),
        (0.96597, 0.1296, None),  # 10
        (-4.79524, 0.04679, 1.80518),
        (0.41378, 0.1123, None),
        (1.48136, 0.131, 1.61293),
        (-0.99788, d14, None),  # 14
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

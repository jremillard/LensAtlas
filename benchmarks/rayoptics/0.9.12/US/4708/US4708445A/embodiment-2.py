"""Camera lens, 8 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d15
    1: (1e10, 0.0031, 0.75465),
    2: (2.403588, 0.151, 1.258058),
}


def rows(d4, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (1.1356, 0.0396, 1.68893),  # 1
        (0.7265, 0.0451, None),
        (3.1457, 0.0636, 1.713),
        (-1.6344, d4, None),
        (0.4659, 0.1467, 1.7725),  # 5
        (1.0347, 0.0275, None),
        (-5.9928, 0.0235, 1.58921),
        (0.4357, 0.2013, None),
        (-0.4482, 0.1291, 1.71285),
        (-0.6286, 0.002, None),  # 10
        (-1.5158, 0.045, 1.72),
        (-0.5875, 0.002, None),
        (1.8771, 0.0817, 1.72916),
        (-0.6521, 0.0255, 1.7552),
        (-4.8988, d15, None),  # 15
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
out["m_2"] = magnification(lens)
print(json.dumps(out))

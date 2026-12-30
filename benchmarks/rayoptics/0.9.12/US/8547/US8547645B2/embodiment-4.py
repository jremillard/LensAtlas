"""Camera lens, 8 elements, 59 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16, d18
    1: (1e10, 9.1317, 1.0643, 35.0017, 1.000188),
    2: (148.9395, 15.6779, 9.4755, 58.889, 1.000565),
    3: (95.6716, 3.6939, 23.8529, 76.4792, 1.000898),
}


def rows(d6, d12, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (46.282, 3.68, 1.757),  # 1
        (0.0, 0.1, None),
        (31.4, 3.75, 1.883),
        (42.505, 1.9, None),
        (186.077, 1.76, 1.6727),  # 5
        (25.377, d6, None),
        (0.0, 4.0, None),
        (-21.956, 1.34, 1.71736),
        (215.898, 9.45, 1.6968),
        (-32.424, 0.1, None),  # 10
        (184.91, 3.27, 1.834),
        (-68.965, d12, None),
        (-140.665, 3.0, 1.883),
        (-46.304, 4.9, None),
        (-34.821, 1.2, 1.72825),  # 15
        (-75.573, d16, None),
        (0.0, 3.0, 1.5168),
        (0.0, d18, None),  # 18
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

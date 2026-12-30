"""Camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d16
    1: (1e10, 0.0031, 0.755396),
    2: (2.38326, 0.151, 1.259887),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (1.1102, 0.0396, 1.68893),  # 1
        (0.7068, 0.045, None),
        (3.2268, 0.0634, 1.713),
        (-1.6134, d4, None),
        (0.464, 0.148, 1.7725),  # 5
        (1.023, 0.0274, None),
        (-6.5917, 0.0235, 1.58921),
        (0.43, 0.2134, None),
        (-0.4558, 0.0215, 1.6825),
        (1.7661, 0.1073, 1.72),  # 10
        (-0.6363, 0.002, None),
        (-1.3843, 0.0446, 1.72),
        (-0.6025, 0.002, None),
        (2.1499, 0.0775, 1.72916),
        (-0.5743, 0.0255, 1.7552),  # 15
        (-3.4128, d16, None),  # 16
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

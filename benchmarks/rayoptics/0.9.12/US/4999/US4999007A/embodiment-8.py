"""Zoom lens, 6 elements, 9 to 18.02 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d6, d13
    1: (30.753, 1.0, 14.911698),
    2: (17.651, 7.868, 14.911493),
    3: (11.143, 14.699, 14.911272),
}


def rows(d4, d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (37.4933, 1.1891, 1.691),  # 1
        (12.669, 1.0482, None),
        (12.0453, 3.0349, 1.5927),
        (12.5661, d4, None),
        (25.9191, 1.9969, 1.72916),  # 5
        (-46.7549, d6, None),
        (0.0, 2.3623, None),
        (19.7612, 1.7501, 1.7725),
        (-53.1539, 0.6564, None),
        (-10.1149, 1.0, 1.78472),  # 10
        (13.5657, 1.3194, None),
        (47.9899, 2.0438, 1.8061),
        (-9.1562, d13, None),  # 13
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

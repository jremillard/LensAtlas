"""Zoom lens, 11 elements, 9.298 to 26.162 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d27
    1: (0.6, 0.501, 17.052, 0.246457),
    2: (9.449, 1.228, 7.475, 0.246409),
    3: (16.82, 0.5, 0.832, 0.246748),
}


def rows(d4, d8, d10, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (24.8856, 1.75, 1.84666),  # 1
        (19.5041, 0.6, None),
        (21.218, 6.3, 1.6968),
        (239.6605, d4, None),
        (40.0102, 0.9, 1.6968),  # 5
        (9.0012, 4.2, None),
        (-20.7938, 1.0, 1.6968),
        (37.9948, d8, None),
        (22.7156, 2.6, 1.84666),
        (-170.0296, d10, None),  # 10
        (0.0, 2.5, None),
        (35.9655, 3.0, 1.7725),
        (-25.7842, 0.9, None),
        (-13.8639, 1.2, 1.84666),
        (-25.2115, 3.3702, None),  # 15
        (51.9746, 1.2, 1.84666),
        (24.1331, 1.0, None),
        (56.0279, 1.2, 1.84666),
        (22.8461, 1.2, None),
        (30.1041, 5.6, 1.6968),  # 20
        (-17.6131, 0.15, None),
        (19.6943, 3.0, 1.6968),
        (77.5888, 9.5, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.5, None),  # 25
        (0.0, 1.3, 1.51633),
        (0.0, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

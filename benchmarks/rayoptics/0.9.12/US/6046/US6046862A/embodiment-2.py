"""Zoom lens, 10 elements, 10 to 27.96 mm, f/2.5 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20
    1: (0.737, 15.606, 4.101, 11.89661),
    2: (12.342, 4.003, 2.973, 13.02407),
}


def rows(d5, d11, d12, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (41.366, 1.44, 1.80518),  # 1
        (22.6, 5.48, 1.5168),
        (255.611, 0.18, None),
        (20.663, 4.0, 1.6968),
        (57.999, d5, None),  # 5
        (47.335, 1.12, 1.7725),
        (6.952, 3.07, None),
        (-40.482, 0.96, 1.7725),
        (26.522, 0.18, None),
        (13.222, 2.48, 1.84666),  # 10
        (60.177, d11, None),
        (0.0, d12, None),
        (146.149, 2.04, 1.834),
        (-20.105, 0.18, None),
        (9.606, 3.39, 1.6211),  # 15
        (-46.227, 0.18, None),
        (-26.973, 4.32, 1.84666),
        (9.102, 0.8, None),
        (57.696, 2.32, 1.72),
        (-17.111, d20, None),  # 20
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
print(json.dumps(out))

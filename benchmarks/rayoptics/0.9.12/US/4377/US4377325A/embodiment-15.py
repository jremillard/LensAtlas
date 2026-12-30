"""Zoom lens, 9 elements, 103.21 to 193.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (5.861, 38.303, 7.685, 105.032963),
    2: (26.861, 17.303, 28.685, 105.00761),
    3: (40.861, 3.303, 42.685, 104.819992),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (102.732, 5.8, 1.641),  # 1
        (-162.479, 2.3, 1.61293),
        (361.524, d3, None),
        (-83.421, 2.0, 1.62012),
        (32.836, 4.0, 1.76182),  # 5
        (71.388, d6, None),
        (121.646, 2.1, 1.69895),
        (33.117, 7.3, 1.6583),
        (-88.167, d9, None),
        (53.895, 4.4, 1.6485),  # 10
        (365.658, 6.5, None),
        (-65.215, 2.5, 1.57957),
        (71.468, 3.5, None),
        (-77.557, 3.5, 1.6485),
        (-41.329, d15, None),  # 15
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

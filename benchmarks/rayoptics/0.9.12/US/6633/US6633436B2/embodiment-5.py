"""Zoom lens for a projector, 14 elements, 32.33 to 41.71 mm, f/1.8 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d25, d29
    1: (12.42, 16.5, 0.43, 11.93, 0.47, 2.1973),
    2: (7.43, 15.66, 3.76, 10.84, 4.08, 2.1811),
    3: (3.5, 14.46, 7.42, 10.14, 6.25, 2.1817),
}


def rows(d6, d12, d16, d18, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (94.378, 4.04, 1.83876),  # 1
        (457.323, 0.15, None),
        (98.832, 2.33, 1.56583),
        (25.566, 10.89, None),
        (-62.973, 1.94, 1.60524),  # 5
        (105.324, d6, None),
        (-198.885, 1.48, 1.81185),
        (81.038, 1.2, None),
        (169.64, 5.47, 1.77582),
        (-54.097, 0.13, None),  # 10
        (36.866, 5.63, 1.83876),
        (1985.139, d12, None),
        (203.213, 4.22, 1.64233),
        (-26.57, 1.07, 1.81185),
        (-60.508, 0.22, None),  # 15
        (0.0, d16, None),
        (179.976, 1.07, 1.57365),
        (26.88, d18, None),
        (-16.756, 1.48, 1.70386),
        (61.279, 7.24, 1.48898),  # 20
        (-28.139, 0.13, None),
        (-85.699, 3.63, 1.6612),
        (-39.813, 0.13, None),
        (498.715, 5.19, 1.6612),
        (-58.433, d25, None),  # 25
        (99.377, 7.06, 1.66966),
        (-73.631, 10.07, None),
        (0.0, 32.4, 1.51805),
        (0.0, d29, None),  # 29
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

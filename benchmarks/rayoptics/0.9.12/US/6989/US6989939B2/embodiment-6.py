"""Zoom projector lens 28.78 to 34.42 mm F/1.6, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (23.58, 3.0, 3.15),
    2: (15.45, 6.98, 2.24),
    3: (8.07, 10.9, 1.38),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (83.188, 4.0, 1.81028),  # 1
        (549.175, 0.1, None),
        (51.85, 2.3, 1.51805),
        (31.423, 5.1, None),
        (138.983, 2.0, 1.51805),  # 5
        (41.999, d6, None),
        (-60.445, 1.3, 1.70384),
        (119.783, 0.03, None),
        (116.599, 2.5, 1.83897),
        (-86.363, 0.2, None),  # 10
        (60.063, 2.5, 1.78968),
        (-537.895, d12, None),
        (-35.458, 1.3, 1.60524),
        (18.555, 4.0, 1.81185),
        (51.158, d15, None),  # 15
        (62.466, 1.5, 1.70384),
        (42.227, 1.49, None),
        (-2271.505, 3.0, 1.69948),
        (-33.642, 0.2, None),
        (318.427, 1.2, 1.65174),  # 20
        (29.536, 3.0, 1.80768),
        (71.19, 6.97, None),
        (-17.657, 1.4, 1.70384),
        (65.392, 8.0, 1.48898),
        (-22.885, 0.15, None),  # 25
        (173.462, 6.0, 1.72305),
        (-38.778, 0.5, None),
        (45.697, 4.5, 1.60524),
        (0.0, 2.0, None),
        (0.0, 26.0, 1.51805),  # 30
        (0.0, 23.3, 1.81185),
        (0.0, 6.992011, None),  # 32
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

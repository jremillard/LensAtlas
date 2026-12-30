"""Zoom projector lens 28.7 to 34.48 mm F/2, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (31.85, 2.68, 1.86),
    2: (21.17, 7.16, 1.43),
    3: (12.03, 11.64, 0.99),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (109.403, 4.0, 1.81028),  # 1
        (1957.567, 0.1, None),
        (66.686, 2.3, 1.51805),
        (38.539, 4.26, None),
        (175.433, 2.0, 1.51805),  # 5
        (48.864, d6, None),
        (-60.467, 1.3, 1.70384),
        (72.597, 0.11, None),
        (78.956, 3.0, 1.83897),
        (-70.463, 0.2, None),  # 10
        (76.348, 2.5, 1.78968),
        (-795.795, d12, None),
        (-30.825, 1.3, 1.60524),
        (17.965, 3.5, 1.81185),
        (70.954, d15, None),  # 15
        (43.652, 1.5, 1.70384),
        (37.953, 2.06, None),
        (124.147, 3.0, 1.69948),
        (-37.166, 0.2, None),
        (378.251, 1.2, 1.65174),  # 20
        (23.611, 2.6, 1.80768),
        (42.828, 6.22, None),
        (-16.031, 1.4, 1.70384),
        (65.11, 7.0, 1.48898),
        (-20.625, 0.15, None),  # 25
        (269.055, 4.5, 1.72305),
        (-38.925, 0.5, None),
        (40.502, 4.5, 1.60524),
        (0.0, 2.0, None),
        (0.0, 26.0, 1.51805),  # 30
        (0.0, 23.3, 1.81185),
        (0.0, 6.99766, None),  # 32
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

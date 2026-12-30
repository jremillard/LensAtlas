"""Zoom projector lens 28.7 to 34.48 mm F/2, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (23.26, 2.86, 3.48),
    2: (15.72, 5.02, 2.55),
    3: (8.14, 7.63, 1.19),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (79.288, 3.5, 1.83876),  # 1
        (505.657, 0.1, None),
        (54.897, 2.3, 1.60678),
        (34.189, 5.72, None),
        (270.019, 2.0, 1.60678),  # 5
        (43.527, d6, None),
        (55.486, 1.3, 1.76787),
        (41.852, 0.95, None),
        (200.344, 2.0, 1.81028),
        (143904.297, 0.2, None),  # 10
        (35.985, 2.5, 1.83876),
        (383.298, d12, None),
        (-50.317, 1.3, 1.60524),
        (15.728, 2.5, 1.81185),
        (41.567, d15, None),  # 15
        (35.322, 1.0, 1.70384),
        (23.548, 2.13, None),
        (-43.974, 2.3, 1.69948),
        (-26.547, 0.2, None),
        (50.585, 2.0, 1.6612),  # 20
        (-213.646, 1.0, 1.8541),
        (74.781, 5.48, None),
        (-14.562, 1.4, 1.70384),
        (106.916, 7.0, 1.48898),
        (-19.132, 0.15, None),  # 25
        (374.447, 6.0, 1.69948),
        (-30.622, 0.5, None),
        (46.892, 4.0, 1.60524),
        (0.0, 2.0, None),
        (0.0, 26.0, 1.51805),  # 30
        (0.0, 23.3, 1.81185),
        (0.0, 6.996335, None),  # 32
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

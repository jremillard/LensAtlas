"""Zoom projector lens 15.1 to 17.97 mm F/1.94, embodiment 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 15
EPD = 0.75  # no value depends on it

POSITIONS = {  # d6, d12, d21, d24
    1: (20.24, 2.8, 1.84, 0.5),
    2: (14.03, 4.19, 2.47, 4.68),
    3: (7.83, 7.0, 1.69, 8.86),
}


def rows(d6, d12, d21, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (132.386, 4.0, 1.81185),  # 1
        (518.208, 0.1, None),
        (65.996, 2.5, 1.48898),
        (29.289, 8.11, None),
        (146.039, 2.5, 1.48898),  # 5
        (34.481, d6, None),
        (64.915, 2.0, 1.77582),
        (41.536, 33.85, None),
        (429.6, 2.0, 1.81028),
        (2111.95, 2.27, None),  # 10
        (41.435, 2.5, 1.70384),
        (-426.038, d12, None),
        (85.899, 1.5, 1.78968),
        (16.13, 4.28, None),
        (69.615, 2.5, 1.81028),  # 15
        (-826.347, 18.68, None),
        (-145.035, 4.59, 1.78968),
        (-25.005, 0.15, None),
        (-69.546, 4.5, 1.72305),
        (-21.058, 1.5, 1.81028),  # 20
        (142.425, d21, None),
        (272.798, 1.4, 1.70384),
        (34.236, 6.5, 1.48898),
        (-40.394, d24, None),
        (54.596, 4.0, 1.69948),  # 25
        (-195.203, 2.0, None),
        (0.0, 40.0, 1.74753),
        (0.0, 25.0, 1.74753),
        (0.0, 6.981926, None),  # 29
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

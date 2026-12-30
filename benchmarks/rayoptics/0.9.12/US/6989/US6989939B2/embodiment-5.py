"""Zoom projector lens 28.77 to 34.39 mm F/1.6, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (24.72, 3.59, 2.62),
    2: (15.62, 7.85, 2.06),
    3: (7.48, 12.03, 1.58),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (84.827, 3.5, 1.81028),  # 1
        (535.92, 0.1, None),
        (56.281, 2.3, 1.51805),
        (33.298, 4.74, None),
        (189.847, 2.0, 1.51805),  # 5
        (46.931, d6, None),
        (-59.236, 1.3, 1.70384),
        (306.917, 0.12, None),
        (436.589, 2.5, 1.83897),
        (-77.033, 0.2, None),  # 10
        (70.197, 2.5, 1.78968),
        (-233.799, d12, None),
        (-32.828, 1.3, 1.60524),
        (17.707, 4.0, 1.81185),
        (52.714, d15, None),  # 15
        (84.92, 1.5, 1.70384),
        (48.989, 1.37, None),
        (-650.383, 3.0, 1.69948),
        (-30.728, 0.2, None),
        (-131.797, 1.2, 1.65174),  # 20
        (36.173, 3.0, 1.80768),
        (1491.47, 5.39, None),
        (-17.595, 1.4, 1.70384),
        (65.52, 8.0, 1.48898),
        (-22.298, 0.15, None),  # 25
        (136.588, 6.0, 1.72305),
        (-41.622, 0.5, None),
        (53.522, 4.5, 1.60524),
        (0.0, 2.0, None),
        (0.0, 26.0, 1.51805),  # 30
        (0.0, 23.3, 1.81185),
        (0.0, 7.313021, None),  # 32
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

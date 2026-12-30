"""Telephoto lens, 7 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d12
    1: (20.5368, 10.5959, 47.168072),
    2: (22.545, 3.925, 51.851939),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (175.8447, 2.9072, 1.497),  # 1
        (-77.8818, 0.3116, None),
        (29.0626, 4.3123, 1.43389),
        (-81.538, 1.1616, None),
        (-76.2256, 1.6898, 1.8044),  # 5
        (212.5711, d6, None),
        (-118.6128, 1.4691, 1.80518),
        (-24.981, 0.8274, 1.6134),
        (23.6617, d9, None),
        (193.4989, 0.815, 1.68893),  # 10
        (19.8467, 2.1665, 1.70154),
        (-70.201, d12, None),  # 12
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
print(json.dumps(out))

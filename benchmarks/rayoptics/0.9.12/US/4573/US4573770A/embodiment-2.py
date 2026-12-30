"""Telephoto lens, 7 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d12
    1: (26.7082, 11.0252, 42.427579),
    2: (29.169, 5.136, 45.857518),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (136.5419, 2.912, 1.456),  # 1
        (-73.1087, 0.3112, None),
        (29.9494, 3.9034, 1.43389),
        (-111.3338, 1.1629, None),
        (-100.3938, 1.6917, 1.79952),  # 5
        (148.9689, d6, None),
        (-54.0767, 1.471, 1.80518),
        (-18.9307, 0.8277, 1.6134),
        (21.4914, d9, None),
        (100.5557, 0.8159, 1.70154),  # 10
        (15.124, 2.1685, 1.726),
        (-56.5946, d12, None),  # 12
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

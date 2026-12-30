"""Zoom lens, 16 elements, 82.4 to 388.2 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d25, d28
    1: (4.45, 21.81, 10.74, 50.94, 26.98, 41.029615),
    2: (46.06, 12.0, 20.56, 38.41, 17.01, 63.515662),
    3: (65.72, 1.49, 31.07, 42.11, 4.07, 72.741878),
}


def rows(d5, d12, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (219.7439, 3.6, 1.79504),  # 1
        (111.1554, 9.5, 1.49782),
        (-287.913, 0.2, None),
        (80.3918, 7.7, 1.49782),
        (294.8146, d5, None),  # 5
        (-437.3943, 1.8, 1.83481),
        (55.5806, 4.0, None),
        (-335.8995, 1.7, 1.72916),
        (40.5343, 5.0, 1.7847),
        (-254.6206, 5.2, None),  # 10
        (-63.826, 2.0, 1.734),
        (775.2289, d12, None),
        (91.631, 5.5, 1.60311),
        (-97.1523, 0.2, None),
        (93.2203, 5.2, 1.49782),  # 15
        (-86.4633, 2.0, 1.80809),
        (-156.6859, 1.6, None),
        (0.0, d18, None),
        (-51.6524, 2.5, 1.48749),
        (-169.2097, d20, None),  # 20
        (203.9117, 2.9, 1.48749),
        (-81.3372, 0.2, None),
        (60.5772, 5.1, 1.48749),
        (-46.7896, 1.5, 1.80518),
        (-118.9322, d25, None),  # 25
        (-142.6521, 4.0, 1.80518),
        (-27.4184, 1.4, 1.795),
        (62.3203, d28, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

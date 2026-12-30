"""Endoscope objective, 7 elements, 1.081 to 0.936 mm, f/3.51 to 3.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d9, d15, d17
    1: (0.1891, 0.0408, 0.00339),
    2: (0.1084, 0.1215, 0.003433),
    3: (0.0345, 0.1954, 0.003411),
}


def rows(d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.4139, 0.1966, 1.51633),  # 1
        (3.4436, 0.2345, None),
        (0.1934, 0.1449, 1.51633),
        (0.1798, 0.0115, None),
        (0.0, 0.0115, None),  # 5
        (-0.1972, 0.0345, 1.58913),
        (0.2367, 0.0207, None),
        (0.0, 0.0575, 1.883),
        (0.0, d9, None),
        (0.0, 0.1023, 1.72916),  # 10
        (-0.2267, 0.0483, 1.84666),
        (-0.3271, 0.0149, None),
        (0.3711, 0.123, 1.618),
        (-0.2685, 0.0345, 1.78472),
        (-0.9654, d15, None),  # 15
        (0.0, 0.0805, 1.51633),
        (0.0, d17, None),  # 17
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

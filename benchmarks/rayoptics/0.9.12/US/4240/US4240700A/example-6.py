"""Zoom lens, 12 elements, 28.8 to 83 mm, f/3.5 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d21, d23
    1: (0.98, 32.08, 1.09, 41.856661),
    2: (9.37, 23.69, 8.22, 41.868503),
    3: (27.63, 5.43, 36.95, 41.816233),
}


def rows(d3, d9, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (98.268, 2.0, 1.80518),  # 1
        (56.851, 8.06, 1.816),
        (7200.0, d3, None),
        (128.547, 1.2, 1.863),
        (18.176, 8.89, None),  # 5
        (-75.123, 1.4, 1.618),
        (62.479, 0.1, None),
        (33.0, 3.89, 1.76182),
        (2639.805, d9, None),
        (38.025, 1.8, 1.816),  # 10
        (126.5, 0.1, None),
        (23.37, 1.87, 1.804),
        (40.949, 3.54, None),
        (27.773, 1.78, 1.64),
        (63.99, 1.5, None),  # 15
        (-505.7, 2.78, 1.84666),
        (18.425, 2.02, None),
        (206.849, 1.8, 1.55361),
        (-55.409, 0.5, None),
        (755.31, 1.8, 1.5927),  # 20
        (-60.691, d21, None),
        (52.2, 2.5, 1.58144),
        (102.0, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

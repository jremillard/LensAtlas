"""Camera lens, 14 elements, 22.1 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (66.844, 12.0, 1.51633),  # 1
    (174.944, 0.2, None),
    (51.872, 3.2, 1.60311),
    (24.73, 12.26, None),
    (92.254, 2.5, 1.6968),  # 5
    (23.952, 14.76, None),
    (153.24, 7.27, 1.64769),
    (-69.262, 2.69, None),
    (37.022, 2.0, 1.6968),
    (23.947, 3.6, None),  # 10
    (25.399, 4.42, 1.84666),
    (27.623, 4.94, None),
    (-62.729, 4.2, 1.834),
    (-28.825, 11.65, None),
    (-25.729, 2.5, 1.84666),  # 15
    (56.708, 14.69, 1.6968),
    (-33.863, 0.2, None),
    (93.716, 12.08, 1.6968),
    (-86.42, 0.19, None),
    (-764.222, 4.58, 1.6968),  # 20
    (-134.065, 14.11, None),
    (177.672, 5.86, 1.60311),
    (-220.043, 4.7, None),
    (47.441, 5.49, 1.51633),
    (122.99, 7.1, None),  # 25
    (-43.645, 3.0, 1.51633),
    (-140.619, 7.925364, None),  # 27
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

"""Camera lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.60845, 0.1865, 1.56873),  # 1
    (4.18103, 0.0056, None),
    (0.96881, 0.0699, 1.691),
    (0.42106, 0.1865, None),
    (1.21657, 0.0699, 1.691),  # 5
    (0.43682, 0.1259, None),
    (1.69992, 0.1072, 1.80518),
    (4.66243, 0.0056, None),
    (1.6167, 0.5129, 1.59551),
    (-0.70561, 0.0769, None),  # 10
    (-1.11446, 0.2191, 1.84666),
    (2.97617, 0.0326, None),
    (-2.11409, 0.0932, 1.617),
    (-0.66761, 0.0056, None),
    (-9.75334, 0.0932, 1.617),  # 15
    (-0.98634, 1.737414, None),  # 16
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

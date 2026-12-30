"""Camera lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.7666, 0.1224, 1.67003),  # 1
    (4.9516, 0.0041, None),
    (0.7273, 0.0408, 1.6393),
    (0.3746, 0.1714, None),
    (3.9617, 0.0408, 1.64328),  # 5
    (0.5111, 0.0984, None),
    (0.7896, 0.5274, 1.7552),
    (8.2189, 0.082, None),
    (2.0074, 0.1896, 1.6935),
    (-1.0429, 0.0408, 1.80518),  # 10
    (1.839, 0.0584, None),
    (-1.4726, 0.0898, 1.6779),
    (-0.6347, 0.0041, None),
    (45.0332, 0.0824, 1.6779),
    (-1.1716, 1.559606, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

"""Endoscope objective, 7 elements, 0.96 mm, f/5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2854, 1.883),  # 1
    (0.6261, 0.3777, None),
    (0.0, 0.1924, 1.51399),
    (0.0, 0.0103, None),
    (3.6661, 1.3155, 1.7725),  # 5
    (-1.2411, 0.0621, None),
    (0.0, 0.0, None),
    (0.0, 0.0944, 1.74),
    (0.0, 0.0312, 1.524),
    (-5.3843, 0.2361, 1.56384),  # 10
    (5.3843, 0.0312, 1.524),
    (0.0, 0.0944, 1.74),
    (0.0, 0.0504, None),
    (0.0, 0.1924, 1.51399),
    (0.0, 0.049, None),  # 15
    (3.5817, 0.8067, 1.6968),
    (-0.7899, 0.1737, 1.84666),
    (-3.1151, 0.8206, None),
    (0.0, 0.6205, 1.51633),
    (0.0, 0.7757, 1.52287),  # 20
    (0.0, 3.2016e-06, None),  # 21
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

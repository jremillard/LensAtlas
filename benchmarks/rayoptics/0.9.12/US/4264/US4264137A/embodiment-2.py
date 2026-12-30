"""Camera lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.59211, 0.1856, 1.62041),  # 1
    (3.44646, 0.0046, None),
    (0.90791, 0.0696, 1.6583),
    (0.38145, 0.2098, None),
    (1.08365, 0.0696, 1.713),  # 5
    (0.50032, 0.1132, None),
    (1.75845, 0.2251, 1.7552),
    (27.907, 0.007, None),
    (6.47938, 0.355, 1.61659),
    (-0.67563, 0.0743, None),  # 10
    (-1.03258, 0.2506, 1.84666),
    (2.69265, 0.051, None),
    (-3.14093, 0.0849, 1.618),
    (-0.71801, 0.007, None),
    (-8.39036, 0.1369, 1.618),  # 15
    (-0.94081, 1.748376, None),  # 16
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

"""Wide-angle lens, 13 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.1376, 0.2628, 1.58913),  # 1
    (3.9718, 0.0057, None),
    (1.4701, 0.0857, 1.8061),
    (0.697, 0.2943, None),
    (1.6192, 0.0685, 1.79952),  # 5
    (0.7007, 0.2246, None),
    (8.0445, 0.1371, 1.58913),
    (-2.9543, 0.0744, None),
    (3.6069, 0.0571, 1.7725),
    (0.7194, 0.1363, None),  # 10
    (1.4963, 0.1714, 1.80518),
    (-1.9753, 0.4726, 1.51633),
    (-0.7925, 0.1143, None),
    (-9.4189, 0.4468, 1.51633),
    (-0.7249, 0.0571, 1.7552),  # 15
    (9.9349, 0.0485, None),
    (-3.3072, 0.1485, 1.51633),
    (-1.0001, 0.0057, None),
    (-2.5532, 0.0571, 1.883),
    (1.5645, 0.4114, 1.51633),  # 20
    (-1.1703, 0.0057, None),
    (31.5042, 0.2114, 1.7725),
    (-2.216, 2.085732, None),  # 23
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

"""Wide-angle lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (290.17, 19.9, 1.618),  # 1
    (891.67, 0.49, None),
    (119.8, 5.83, 1.741),
    (56.08, 19.47, None),
    (110.59, 5.87, 1.64),  # 5
    (61.82, 12.23, None),
    (126.08, 5.83, 1.64),
    (82.04, 19.85, None),
    (175.98, 59.81, 1.80518),
    (-304.6, 15.05, None),  # 10
    (1019.49, 18.88, 1.67),
    (-127.51, 0.49, None),
    (-305.85, 6.6, 1.80518),
    (160.93, 9.37, None),
    (1239.99, 5.87, 1.84666),  # 15
    (187.79, 24.47, 1.58313),
    (-113.12, 0.49, None),
    (-642.38, 12.19, 1.713),
    (-223.24, 0.49, None),
    (-1011.0, 10.83, 1.8061),  # 20
    (-324.47, 178.71761, None),  # 21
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

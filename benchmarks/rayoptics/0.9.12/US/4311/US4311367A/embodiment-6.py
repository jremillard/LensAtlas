"""Camera lens, 10 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (187.0, 19.58, 1.50032),  # 1
    (490.62, 0.35, None),
    (130.86, 3.5, 1.50032),
    (59.09, 20.63, None),
    (143.36, 3.85, 1.60729),  # 5
    (50.35, 20.98, None),
    (1398.6, 13.99, 1.77279),
    (67.13, 34.97, 1.62004),
    (-274.91, 0.35, None),
    (103.15, 37.76, 1.58913),  # 10
    (-101.05, 11.89, None),
    (-70.28, 14.69, 1.75692),
    (178.32, 1.71, None),
    (-335.66, 8.39, 1.62299),
    (-69.23, 6.99, None),  # 15
    (-839.16, 10.49, 1.6228),
    (-69.93, 0.35, None),
    (-73.43, 3.5, 1.62588),
    (-86.73, 167.24, None),  # 19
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

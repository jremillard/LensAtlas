"""Camera lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (178.76, 21.74, 1.804),  # 1
    (328.51, 0.54, None),
    (146.17, 8.15, 1.713),
    (60.03, 40.06, None),
    (109.36, 8.15, 1.713),  # 5
    (56.62, 8.23, None),
    (116.18, 5.43, 1.713),
    (56.14, 6.8, None),
    (160.99, 21.24, 1.59551),
    (-407.21, 0.82, None),  # 10
    (230.55, 5.43, 1.804),
    (62.57, 42.45, 1.61659),
    (-71.94, 8.7, None),
    (-130.41, 37.34, 1.80518),
    (323.41, 3.26, None),  # 15
    (-270.88, 12.5, 1.48606),
    (-73.41, 0.82, None),
    (-292.45, 14.13, 1.48606),
    (-108.62, 0.82, None),
    (-254.89, 15.49, 1.48606),  # 20
    (-110.77, 202.241889, None),  # 21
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

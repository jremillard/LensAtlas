"""Camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (245.33, 16.35, 1.804),  # 1
    (605.14, 0.41, None),
    (104.88, 6.13, 1.713),
    (46.64, 27.15, None),
    (152.1, 4.99, 1.7865),  # 5
    (58.76, 15.7, 1.71736),
    (123.89, 0.98, None),
    (73.6, 4.82, 1.7859),
    (52.07, 17.75, None),
    (142.49, 49.56, 1.757),  # 10
    (-50.46, 6.13, 1.54869),
    (-168.46, 7.48, None),
    (-142.49, 7.36, 1.80518),
    (188.98, 8.63, None),
    (-458.37, 14.84, 1.618),  # 15
    (-82.77, 0.74, None),
    (690.6, 19.05, 1.56873),
    (-121.91, 159.735753, None),  # 18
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

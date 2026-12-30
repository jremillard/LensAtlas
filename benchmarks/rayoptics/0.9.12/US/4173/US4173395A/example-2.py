"""Wide-angle lens, 9 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (156.38, 5.36, 1.58913),  # 1
    (74.059, 25.37, None),
    (192.96, 10.72, 1.62041),
    (-679.98, 0.18, None),
    (53.272, 4.82, 1.62041),  # 5
    (34.84, 17.87, None),
    (-170.094, 38.41, 1.49782),
    (-308.92, 0.36, None),
    (138.29, 10.72, 1.834),
    (-319.709, 12.51, None),  # 10
    (-768.567, 14.58, 1.74077),
    (98.267, 4.11, None),
    (-209.53, 6.07, 1.8061),
    (-65.027, 2.5, None),
    (-104.49, 5.36, 1.6727),  # 15
    (84.689, 10.72, 1.735),
    (-84.716, 134.59, None),  # 17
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

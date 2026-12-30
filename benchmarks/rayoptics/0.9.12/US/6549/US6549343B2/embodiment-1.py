"""Camera lens, 8 elements, 94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (1e10, 1.51),
    2: (4782.42, 3.7),
    3: (564.547, 22.91),
}


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (69.89, 7.17, 1.83481),  # 1
        (359.652, 0.2, None),
        (36.877, 10.52, 1.497),
        (146.632, 3.69, None),
        (252.8, 10.84, 1.74077),  # 5
        (23.619, 6.91, None),
        (0.0, 6.81, None),
        (-35.097, 2.2, 1.62588),
        (41.875, 7.31, 1.804),
        (-60.665, 0.2, None),  # 10
        (191.993, 4.12, 1.80518),
        (-117.826, d12, None),
        (79.48, 2.4, 1.71736),
        (47.981, 6.74, None),
        (63.584, 4.45, 1.53172),  # 15
        (982.252, 39.92, None),  # 16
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))

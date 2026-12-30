"""Camera lens, 13 elements, 51.4 to 50.98 mm, f/2.96 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d24
    1: (1e10, 7.61, 55.95),
    2: (35.85, 2.62, 112.14),
}


def rows(d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (125.429, 4.0, 1.48749),  # 1
        (220.105, 5.0, None),
        (66.423, 2.6, 1.5927),
        (24.969, 13.68, None),
        (-121.868, 2.2, 1.5927),  # 5
        (42.161, 7.58, None),
        (49.133, 9.35, 1.74951),
        (-132.218, 1.01, None),
        (79.739, 2.0, 1.65412),
        (32.861, 5.58, None),  # 10
        (37.052, 5.0, 1.85478),
        (104.972, d12, None),
        (69.664, 8.4, 1.497),
        (-27.999, 1.9, 1.8),
        (-43.373, 0.2, None),  # 15
        (39.997, 7.2, 1.618),
        (-39.997, 1.3, 1.65412),
        (31.106, 4.44, None),
        (0.0, 6.53, None),
        (-23.504, 1.2, 1.95375),  # 20
        (69.428, 5.5, 1.497),
        (-23.68, 0.4, None),
        (678.216, 4.3, 2.001),
        (-53.182, d24, None),  # 24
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

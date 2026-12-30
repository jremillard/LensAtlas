"""Zoom lens, 18 elements, 81.6 to 392 mm, f/4.59 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d21, d27, d32
    1: (12.385, 42.241, 8.98, 39.432, 18.379, 52.412561),
    2: (45.589, 16.728, 19.588, 11.781, 18.556, 61.588594),
    3: (51.052, 2.0, 17.98, 2.0, 19.067, 81.727252),
}


def rows(d7, d14, d19, d21, d27, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (296.532, 2.5, 1.85026),  # 1
        (99.157, 7.768, 1.49782),
        (-5648.049, 0.1, None),
        (107.361, 6.853, 1.49782),
        (1442.619, 0.1, None),  # 5
        (87.207, 7.958, 1.49782),
        (1442.621, d7, None),
        (1295.063, 2.0, 1.816),
        (43.784, 5.132, None),
        (-72.122, 2.0, 1.603),  # 10
        (40.058, 6.018, 1.84666),
        (-127.005, 1.379, None),
        (-58.482, 2.0, 1.83481),
        (184.347, d14, None),
        (110.569, 5.196, 1.713),  # 15
        (-65.335, 0.2, None),
        (280.819, 6.998, 1.49782),
        (-46.06, 1.8, 1.95),
        (-129.313, d19, None),
        (-80.102, 2.0, 1.64),  # 20
        (-422.53, d21, None),
        (0.0, 2.0, None),
        (44.633, 3.987, 1.49782),
        (224.471, 13.809, None),
        (71.214, 5.405, 1.51742),  # 25
        (-74.26, 1.5, 1.84666),
        (-191.536, d27, None),
        (-997.616, 1.5, 1.883),
        (24.061, 7.006, 1.64769),
        (-45.482, 1.665, None),  # 30
        (-29.745, 1.5, 1.816),
        (-102.45, d32, None),  # 32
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Camera lens, 16 elements, 13.3 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 16
EPD = 0.66  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d32
    1: (1e10, 4.0, 47.98, 16.1),
    2: (450.0, 5.25, 46.21, 16.63),
}


def rows(d6, d13, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (121.106, 3.5, 1.7762),  # 1
        (51.885, 14.5, None),
        (314.112, 10.5, 1.48915),
        (-123.225, 0.2, None),
        (119.817, 2.4, 1.82548),  # 5
        (37.299, d6, None),
        (37.044, 16.5, 1.59667),
        (-198.975, 0.3, None),
        (66.664, 2.1, 1.88814),
        (25.949, 6.5, None),  # 10
        (65.131, 10.5, 1.81264),
        (-41.5, 2.1, 1.88814),
        (56.384, d13, None),
        (-174.913, 2.0, 1.72309),
        (37.755, 11.0, 1.7231),  # 15
        (271.341, 12.2, None),
        (-133.844, 3.1, 1.81264),
        (103.876, 25.0, 1.5343),
        (-66.92, 3.5, None),
        (-583.432, 6.7, 1.48915),  # 20
        (-175.412, 0.3, None),
        (89.254, 12.2, 1.49845),
        (-129.836, 0.3, None),
        (82.896, 2.9, 1.83931),
        (45.162, 2.4, None),  # 25
        (48.245, 13.5, 1.49845),
        (-317.163, 0.2, None),
        (73.299, 9.0, 1.49845),
        (-4153.7, 2.0, None),
        (0.0, 50.5, 1.69979),  # 30
        (0.0, 18.5, 1.51872),
        (0.0, d32, None),  # 32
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

"""Camera lens, 9 elements, 32 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d17
    1: (1e10, 1.2, 5.2048),
    2: (440.23, 3.2351, 6.8141),
}


def rows(d14, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (35.1646, 5.5, 1.59319),  # 1
        (329.7297, 0.3, None),
        (22.4968, 4.3, 1.59319),
        (61.9156, 0.2, None),
        (21.5844, 5.1, 1.816),  # 5
        (21.89, 1.3, None),
        (57.603, 1.3, 1.6727),
        (10.5222, 4.9, None),
        (0.0, 4.0, None),
        (-11.2286, 1.3, 1.69895),  # 10
        (56.3405, 4.35, 1.883),
        (-19.0163, 0.15, None),
        (583.7537, 2.85, 1.755),
        (-32.8762, d14, None),
        (40.5457, 4.3, 1.883),  # 15
        (-30.1051, 1.4, 1.76182),
        (881.0656, d17, None),
        (0.0, 0.5, 1.5168),
        (0.0, 4.6, None),
        (0.0, 1.87, 1.5168),  # 20
        (0.0, 0.3, None),
        (0.0, 0.7, 1.5168),
        (0.0, 0.5, None),  # 23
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

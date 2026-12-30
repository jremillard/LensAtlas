"""Zoom lens, 17 elements, 36.41 to 193.96 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d31
    1: (2.3, 18.92, 18.31, 53.15),
    2: (21.71, 9.25, 8.57, 78.12),
    3: (36.79, 0.54, 2.2, 94.41),
}


def rows(d5, d13, d19, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (219.97, 1.3, 1.805),  # 1
        (69.27, 8.0, 1.498),
        (-129.41, 0.1, None),
        (50.6, 4.0, 1.797),
        (129.98, d5, None),  # 5
        (121.12, 1.3, 1.903),
        (23.54, 2.8, None),
        (301.35, 4.2, 1.861),
        (-28.77, 1.1, 1.877),
        (189.86, 2.7, None),  # 10
        (-25.19, 1.0, 1.713),
        (32.36, 2.8, 1.861),
        (682.84, d13, None),
        (-260.75, 3.3, 1.517),
        (-41.85, 0.1, None),  # 15
        (37.74, 4.5, 1.519),
        (-59.29, 1.0, None),
        (-41.97, 1.0, 1.861),
        (-93.35, d19, None),
        (0.0, 0.8, None),  # 20
        (74.81, 3.0, 1.517),
        (-108.74, 0.1, None),
        (42.6, 3.9, 1.62),
        (86.9, 7.0, None),
        (-103.53, 2.0, 1.796),  # 25
        (37.43, 2.5, None),
        (-253.2, 2.5, 1.517),
        (-49.39, 0.1, None),
        (81.93, 6.5, 1.518),
        (-23.95, 1.0, 1.788),  # 30
        (-45.57, d31, None),  # 31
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

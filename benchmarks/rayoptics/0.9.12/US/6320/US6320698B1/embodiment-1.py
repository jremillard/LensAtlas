"""Zoom lens, 15 elements, 28.8 to 83.22 mm, f/3.52 to 4.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15, d21, d27
    1: (41.76003, 1.51227, 20.48832, 38.761149),
    2: (1.28383, 19.31217, 2.68842, 56.596779),
}


def rows(d9, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (149.991, 3.0, 1.62041),  # 1
        (323.992, 0.1, None),
        (72.859, 1.7, 1.713),
        (25.449, 8.1, None),
        (-579.75, 1.2, 1.77279),  # 5
        (34.197, 3.5, 1.80458),
        (59.886, 0.1, None),
        (33.227, 2.4, 1.86074),
        (43.3009, d9, None),
        (36.639, 1.2, 1.86074),  # 10
        (22.699, 7.4, 1.48749),
        (-29.749, 1.2, 1.58144),
        (-55.364, 0.1, None),
        (33.652, 3.6, 1.62041),
        (-516.6524, d15, None),  # 15
        (0.0, 1.5, None),
        (-104.82, 1.9, 1.7847),
        (-32.631, 1.0, 1.5168),
        (4434.0, 1.2, None),
        (-52.62, 1.2, 1.56384),  # 20
        (37.001, d21, None),
        (319.0, 5.5, 1.58913),
        (-29.749, 0.1, None),
        (92.773, 3.7, 1.61025),
        (-76.518, 2.8, None),  # 25
        (-29.81, 1.2, 1.79504),
        (-155.945, d27, None),  # 27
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
print(json.dumps(out))

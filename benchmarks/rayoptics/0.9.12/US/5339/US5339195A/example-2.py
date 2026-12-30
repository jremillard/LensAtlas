"""Zoom lens, 10 elements, 36 to 68 mm, f/4.53 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19
    1: (13.518, 25.417465),
    2: (7.429, 34.243082),
    3: (3.012, 46.33566),
}


def rows(d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (480.22, 1.59, 1.834),  # 1
        (17.453, 2.64, None),
        (89.603, 1.51, 1.72916),
        (42.116, 1.13, None),
        (24.114, 2.56, 1.84666),  # 5
        (72.59, d6, None),
        (0.0, 1.0, None),
        (36.923, 3.52, 1.51821),
        (-17.83, 1.5, 1.834),
        (-34.207, 0.2, None),  # 10
        (12.41, 3.34, 1.497),
        (63.59, 1.88, None),
        (-35.05, 1.5, 1.834),
        (15.499, 3.75, 1.54814),
        (-25.812, 1.58, None),  # 15
        (76.607, 2.5, 1.57501),
        (-29.509, 8.1, None),
        (-9.525, 1.51, 1.72916),
        (-32.602, d19, None),  # 19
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

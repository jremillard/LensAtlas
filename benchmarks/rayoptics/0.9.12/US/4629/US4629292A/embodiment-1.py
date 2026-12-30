"""Zoom lens, 12 elements, 71.7 to 204 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (2.676, 30.909, 16.247, 57.560068),
    2: (27.67, 19.949, 2.213, 57.560343),
    3: (42.488, 1.462, 5.882, 57.560215),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (165.681, 2.5, 1.76182),  # 1
        (69.33, 6.5, 1.58913),
        (-1038.455, 0.2, None),
        (84.754, 5.0, 1.58913),
        (0.0, d5, None),  # 5
        (-312.4, 3.6, 1.84666),
        (-38.993, 1.5, 1.713),
        (51.61, 3.8, None),
        (-45.354, 1.5, 1.6968),
        (289.218, d10, None),  # 10
        (116.18, 6.1, 1.56883),
        (-29.903, 1.5, 1.7552),
        (-56.514, d13, None),
        (34.56, 6.0, 1.56883),
        (529.24, 7.22, None),  # 15
        (-116.18, 2.0, 1.80518),
        (170.977, 20.31, None),
        (137.015, 5.0, 1.58144),
        (-52.829, 9.48, None),
        (-25.22, 2.0, 1.713),  # 20
        (-50.5, d21, None),  # 21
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

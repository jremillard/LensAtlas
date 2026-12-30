"""Zoom lens, 10 elements, 2.27 to 5.92 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.11  # no value depends on it

POSITIONS = {  # d6, d14, d23
    1: (17.05, 1.0, 4.798516),
    2: (1.0, 11.88, 4.800087),
}


def rows(d6, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (31.823, 1.0, 1.73861),  # 1
        (9.23, 5.03, None),
        (-86.332, 1.8, 1.855),
        (-26.924, 0.42, None),
        (-45.018, 1.0, 1.84495),  # 5
        (15.691, d6, None),
        (50.966, 1.86, 1.855),
        (-16.436, 3.08, None),
        (-7.821, 5.0, 1.855),
        (31.267, 0.41, None),  # 10
        (-708.275, 2.22, 1.67877),
        (-11.874, 0.1, None),
        (26.204, 2.84, 1.72636),
        (-15.114, d14, None),
        (0.0, 2.0, None),  # 15
        (-9.723, 3.58, 1.855),
        (14.876, 0.26, None),
        (34.62, 2.1, 1.81668),
        (-12.93, 0.25, None),
        (11.47, 2.96, 1.75154),  # 20
        (-22.623, 1.0, None),
        (0.0, 3.3, 1.51633),
        (0.0, d23, None),  # 23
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

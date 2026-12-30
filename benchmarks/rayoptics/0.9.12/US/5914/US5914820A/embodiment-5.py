"""Zoom lens, 12 elements, 72.5 to 48.3 mm, f/3 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d15, d24
    1: (4.0, 22.187, 8.0, 12.223835),
    2: (17.555, 11.196, 16.0, 12.224336),
    3: (33.685, 2.5, 20.0, 12.224755),
}


def rows(d4, d9, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (353.937, 3.0, 1.67),  # 1
        (39.026, 9.0, None),
        (44.819, 6.0, 1.74),
        (60.142, d4, None),
        (141.427, 6.0, 1.62041),  # 5
        (-243.152, 1.0, None),
        (92.373, 6.0, 1.62041),
        (-49.728, 2.0, 1.84666),
        (-100.052, d9, None),
        (50.851, 5.0, 1.77551),  # 10
        (-495.255, 2.0, None),
        (-1256.708, 2.0, 1.5168),
        (34.318, 8.0, None),
        (-48.476, 3.0, 1.58144),
        (67.229, d15, None),  # 15
        (-224.53, 3.0, 1.80518),
        (93.882, 12.0, 1.62041),
        (-49.708, 0.1, None),
        (191.651, 6.0, 1.62041),
        (-194.438, 0.1, None),  # 20
        (73.204, 6.0, 1.62041),
        (329.202, 5.0, None),
        (0.0, 40.0, 1.5168),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

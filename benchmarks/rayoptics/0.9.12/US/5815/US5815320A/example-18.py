"""Zoom lens, 10 elements, 39.04 to 111.52 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12, d18
    1: (2.9, 3.76, 13.82, 6.223494),
    2: (11.91, 2.49, 6.6, 24.533951),
    3: (22.74, 1.51, 1.04, 48.531281),
}


def rows(d3, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (27.243, 1.3, 1.84666),  # 1
        (22.421, 2.8, 1.48749),
        (263.666, d3, None),
        (0.0, 2.15, None),
        (-15.714, 0.8, 1.7432),  # 5
        (17.564, 2.2, 1.48749),
        (-38.955, 1.26, None),
        (93.447, 2.36, 1.84666),
        (-25.249, d9, None),
        (188.681, 1.1, 1.84666),  # 10
        (14.87, 4.5, 1.713),
        (-24.971, d12, None),
        (-32.62, 2.8, 1.84666),
        (-19.223, 0.15, None),
        (-26.534, 1.4, 1.6935),  # 15
        (226.619, 5.56, None),
        (-16.011, 1.7, 1.7432),
        (-41.299, d18, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

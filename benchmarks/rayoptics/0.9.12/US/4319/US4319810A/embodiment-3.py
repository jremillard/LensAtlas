"""Copying lens, 6 elements, 99.832 to 100.03 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d10
    1: (1.934, 1.91, 74.78789),
    2: (2.058, 1.786, 82.98776),
    3: (2.554, 1.29, 123.7426),
    4: (2.976, 0.868, 174.2993),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (30.08, 12.647, 1.744),  # 1
        (409.165, 2.48, 1.64831),
        (20.037, d3, None),
        (31.692, 4.464, 1.66446),
        (49.596, 9.175, None),  # 5
        (-91.256, 4.464, 1.62041),
        (-36.403, d7, None),
        (-23.93, 5.704, 1.64831),
        (-136.388, 13.887, 1.717),
        (-33.428, d10, None),  # 10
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_design"] = focal_length(lens)
print(json.dumps(out))

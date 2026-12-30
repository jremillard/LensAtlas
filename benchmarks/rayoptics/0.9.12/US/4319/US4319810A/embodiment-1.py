"""Copying lens, 8 elements, 99.765 to 100.09 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (1.071, 2.428, 67.72765),
    2: (1.143, 2.356, 71.17224),
    3: (1.357, 2.142, 78.18136),
    4: (2.071, 1.428, 119.3665),
    5: (2.571, 0.928, 170.2922),
}


def rows(d3, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (25.704, 11.424, 1.62285),  # 1
        (-1213.8, 3.57, 1.52928),
        (18.307, d3, None),
        (26.775, 1.142, 1.51871),
        (12.709, 4.284, 1.50178),  # 5
        (45.196, 6.0, None),
        (-50.123, 5.14, 1.50178),
        (-11.567, 2.142, 1.51871),
        (-27.018, d9, None),
        (-18.493, 4.57, 1.52928),  # 10
        (249.9, 12.281, 1.62541),
        (-28.787, d12, None),  # 12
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_design"] = focal_length(lens)
print(json.dumps(out))

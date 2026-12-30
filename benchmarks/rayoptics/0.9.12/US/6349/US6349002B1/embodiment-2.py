"""Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.67 to 5.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d11, d15
    1: (17.6827, 1.10865, 3.568565),
    2: (12.09583, 4.82669, 3.568642),
    3: (8.21591, 9.73982, 3.56876),
}


def rows(d3, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (237.2521, 2.5, 1.84666),  # 1
        (-28.9347, 1.1, 1.713),
        (11.4722, d3, None),
        (0.0, 1.8, None),
        (37.5717, 1.7, 1.741),  # 5
        (-15.3275, 0.2, None),
        (5.5549, 3.0, 1.64),
        (-9.4581, 1.6, 1.801),
        (4.2146, 1.0, None),
        (-6.6605, 1.8, 1.48749),  # 10
        (-6.1884, d11, None),
        (19.784, 2.5, 1.64),
        (-19.784, 0.5, None),
        (0.0, 3.34, 1.5168),
        (0.0, d15, None),  # 15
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

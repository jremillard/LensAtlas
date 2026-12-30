"""Zoom lens, 8 elements, 36.023 to 68.795 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (33.561, 43.221108),
    2: (14.818, 52.511639),
    3: (0.761, 65.816423),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (46.411, 1.5, 1.713),  # 1
        (25.766, 6.1, None),
        (136.271, 2.3, 1.6968),
        (37.166, 8.3, None),
        (34.764, 3.8, 1.80518),  # 5
        (51.636, d6, None),
        (86.016, 3.1, 1.4645),
        (-426.543, 0.1, None),
        (32.028, 5.3, 1.52),
        (-365.381, 0.1, None),  # 10
        (20.985, 5.8, 1.52),
        (54.8, 4.0, None),
        (-229.491, 1.5, 1.80518),
        (18.432, 4.5, None),
        (103.23, 3.6, 1.6727),  # 15
        (-40.525, d16, None),  # 16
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

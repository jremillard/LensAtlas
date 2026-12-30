"""Zoom lens, 12 elements, 71.7 to 204 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (2.339, 31.158, 16.234, 55.895195),
    2: (27.333, 20.198, 2.2, 55.895586),
    3: (42.151, 1.711, 5.869, 55.89593),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (184.968, 7.0, 1.62041),  # 1
        (-94.74, 2.5, 1.76182),
        (-518.706, 0.2, None),
        (99.147, 5.0, 1.58913),
        (-1555.363, d5, None),  # 5
        (-452.83, 3.6, 1.84666),
        (-40.114, 1.5, 1.713),
        (52.458, 3.8, None),
        (-45.683, 1.5, 1.6968),
        (196.493, d10, None),  # 10
        (114.506, 6.1, 1.56883),
        (-29.752, 1.5, 1.7552),
        (-56.679, d13, None),
        (35.204, 6.0, 1.56883),
        (1173.735, 7.22, None),  # 15
        (-123.391, 2.0, 1.80518),
        (155.123, 20.31, None),
        (106.299, 5.0, 1.58144),
        (-56.271, 9.48, None),
        (-25.93, 2.0, 1.713),  # 20
        (-59.324, d21, None),  # 21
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

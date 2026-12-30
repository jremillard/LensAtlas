"""Camera lens, 8 elements, 105 to 112 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16
    1: (4.20977, 69.467604),
    2: (8.14357, 54.761916),
    3: (2.19293, 78.450878),
}


def rows(d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (185.3082, 4.0, 1.60311),  # 1
        (-163.2324, 0.1, None),
        (33.0757, 7.0, 1.49782),
        (84.3311, 2.3, None),
        (-282.0428, 1.8, 1.548139),  # 5
        (39.4465, 6.6, None),
        (0.0, 6.5, None),
        (-29.4505, 1.8, 1.61293),
        (-223.1023, 7.5, 1.6935),
        (-37.4314, 0.1, None),  # 10
        (392.7974, 4.5, 1.65844),
        (-76.2736, 6.2824, None),
        (-247.6209, 5.0, 1.723421),
        (-52.9649, d14, None),
        (-40.5667, 2.0, 1.61293),  # 15
        (-1871.6154, d16, None),  # 16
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

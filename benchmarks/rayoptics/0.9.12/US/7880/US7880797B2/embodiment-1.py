"""Camera lens, 12 elements, 60.07 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (1e10, 1.0),
    2: (594.8, 3.453),
    3: (117.5, 13.198),
}


def rows(d10):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (105.511, 1.419, 1.8042),  # 1
        (22.989, 18.881, None),
        (37.877, 5.0, 1.83481),
        (-102.795, 15.545, None),
        (0.0, 4.836, None),  # 5
        (-24.951, 1.29, 1.84666),
        (32.005, 8.397, 1.51742),
        (-25.195, 0.2, None),
        (87.854, 3.02, 1.90366),
        (-67.646, d10, None),  # 10
        (32.16, 3.769, 1.84666),
        (-85.718, 0.9, 1.80518),
        (24.613, 5.0, None),
        (80.0, 1.216, 1.83481),
        (23.022, 4.685, 1.58144),  # 15
        (-59.586, 2.415, None),
        (-120.001, 1.2, 1.7725),
        (120.001, 2.047, None),
        (-37.102, 1.2, 1.7725),
        (272.653, 0.5, None),  # 20
        (70.026, 3.5, 1.62041),
        (-70.026, 44.578, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))

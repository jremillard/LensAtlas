"""Zoom lens, 10 elements, 30.799 to 78.502 mm, f/4.1 to 10.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.8781, 3.792872),
    2: (5.2081, 21.91756),
    3: (1.3241, 48.82024),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.856, 3.0, 1.5186),  # 1
        (56.752, 2.1, None),
        (-21.71, 1.6, 1.78797),
        (131.049, 2.0, None),
        (-57.967, 1.1, 1.77279),  # 5
        (9.708, 4.1, 1.717),
        (-28.234, 0.2, None),
        (23.603, 4.0, 1.54739),
        (-10.646, 1.1, 1.79504),
        (-17.746, 1.86, None),  # 10
        (-99.987, 1.1, 1.61272),
        (-46.043, d12, None),
        (-67.661, 3.3, 1.7495),
        (-16.203, 0.8, None),
        (-17.198, 1.2, 1.86994),  # 15
        (-386.612, 6.1, None),
        (-11.367, 1.2, 1.62041),
        (-27.021, d18, None),  # 18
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

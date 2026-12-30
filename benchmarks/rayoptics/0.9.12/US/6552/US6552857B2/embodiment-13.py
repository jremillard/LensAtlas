"""Lens with several focus positions, 9 elements, 87.65 to 86.75 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16, d18
    1: (17.53, 1.85, 38.972854),
    2: (3.91, 3.61, 50.832171),
}


def rows(d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (47.893, 4.62, 1.6968),  # 1
        (110.989, 0.07, None),
        (36.603, 4.35, 1.5924),
        (58.274, 3.0, None),
        (86.662, 1.67, 1.59551),  # 5
        (28.765, 11.82, None),
        (35.853, 3.1, 1.618),
        (167.053, 3.06, None),
        (-51.623, 3.0, 1.6398),
        (37.308, 2.57, None),  # 10
        (186.745, 1.2, 1.80518),
        (61.78, 0.23, None),
        (47.808, 5.73, 1.834),
        (-46.245, d14, None),
        (-41.659, 3.5, 1.8061),  # 15
        (-25.136, d16, None),
        (-22.662, 1.19, 1.60717),
        (-60.021, d18, None),  # 18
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
print(json.dumps(out))

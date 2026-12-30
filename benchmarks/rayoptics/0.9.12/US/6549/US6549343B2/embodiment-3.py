"""Camera lens, 8 elements, 94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (1e10, 1.21),
    2: (4779.17, 3.2),
    3: (566.607, 20.47),
}


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (70.363, 9.63, 1.804),  # 1
        (519.203, 0.2, None),
        (38.341, 10.15, 1.56907),
        (114.782, 3.46, None),
        (255.536, 10.45, 1.74077),  # 5
        (24.117, 6.94, None),
        (0.0, 6.46, None),
        (-39.95, 2.2, 1.62588),
        (40.808, 7.05, 1.8044),
        (-63.414, 0.2, None),  # 10
        (199.812, 3.93, 1.7495),
        (-121.757, d12, None),
        (163.412, 2.4, 1.71736),
        (50.058, 4.05, None),
        (58.774, 7.14, 1.62004),  # 15
        (-1556.108, 39.55, None),  # 16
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))

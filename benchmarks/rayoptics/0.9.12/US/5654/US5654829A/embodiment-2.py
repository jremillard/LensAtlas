"""Zoom lens, 10 elements, 38.809 to 110.516 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.0894, 4.0239, 2.7541, 15.3352, 9.594391),
    2: (12.0857, 2.6978, 4.0802, 5.339, 32.46897),
    3: (16.2726, 1.5123, 5.2657, 1.1521, 52.07755),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (45.0525, 3.89, 1.5186),  # 1
        (-38.2984, 1.38, 1.86074),
        (-67.7399, d3, None),
        (-21.1121, 1.26, 1.7481),
        (18.7929, 0.88, None),  # 5
        (18.5014, 1.88, 1.86074),
        (57.8271, d7, None),
        (107.9504, 1.76, 1.5186),
        (-25.861, d9, None),
        (0.0, 1.88, None),  # 10
        (40.0922, 3.27, 1.5186),
        (-10.724, 1.51, 1.80518),
        (-19.5245, d13, None),
        (-149.4337, 2.89, 1.80518),
        (-26.0698, 1.63, None),  # 15
        (-32.987, 1.38, 1.84042),
        (-169.9714, 3.77, None),
        (-16.6274, 1.51, 1.77279),
        (-294.9845, d19, None),  # 19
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

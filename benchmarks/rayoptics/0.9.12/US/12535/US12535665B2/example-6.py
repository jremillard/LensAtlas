"""Projection zoom lens with intermediate picture, 7 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 41
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d9, d11, d13, d15, d21, d26, d52
    1: (0.5, 23.06, 37.4, 0.75, 32.83, 1.72, 0.98, 5.0301),
    2: (19.07, 5.59, 13.5, 13.9, 27.5, 19.18, 9.58, 5.0301),
    3: (37.35, 1.93, 5.74, 12.29, 15.11, 38.9, 13.87, 5.0301),
    4: (48.2, 0.61, 13.31, 3.77, 0.55, 53.67, 24.28, 5.0301),
}


def rows(d5, d9, d11, d13, d15, d21, d26, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (99.5724, 2.4991, 1.84666),  # 1
        (60.77, 14.4551, 1.62041),
        (351.4877, 0.2, None),
        (59.0338, 7.524, 1.804),
        (93.5124, d5, None),  # 5
        (49.8128, 1.4991, 1.8707),
        (20.0968, 10.2373, None),
        (-84.4233, 1.1997, 1.83481),
        (40.3922, d9, None),
        (33.2318, 3.2655, 1.76182),  # 10
        (60.9633, d11, None),
        (-36.5336, 1.3329, 1.85026),
        (-49.6751, d13, None),
        (663.5242, 5.0327, 1.89286),
        (-61.941, d15, None),  # 15
        (69.666, 11.5912, 1.53775),
        (-28.5715, 2.8643, 1.59551),
        (-92.5642, 6.0388, None),
        (82.4523, 1.1997, 1.83481),
        (33.709, 7.0083, 1.497),  # 20
        (-291.0958, d21, None),
        (-142.0836, 1.2007, 1.84666),
        (58.3553, 4.0519, None),
        (211.121, 9.4757, 1.59522),
        (-28.5714, 1.2991, 1.84666),  # 25
        (-57.7345, d26, None),
        (151.4529, 5.2705, 1.72916),
        (-122.7749, 8.9563, None),
        (36.4118, 5.5062, 1.7725),
        (70.4459, 60.0732, None),  # 30
        (-18.7792, 4.6936, 1.69895),
        (68.5449, 1.7284, None),
        (-444.7974, 5.0252, 1.83481),
        (-26.4285, 0.3796, None),
        (30.9004, 7.396, 1.53775),  # 35
        (-44.3774, 0.1999, None),
        (23.1123, 6.54, 1.59522),
        (-58.4683, 0.2, None),
        (-50.5998, 5.0061, 1.51742),
        (12.5331, 8.4873, None),  # 40
        (0.0, 2.8449, None),
        (-11.3858, 6.1957, 1.834),
        (81.3016, 0.1, None),
        (91.4344, 5.6045, 1.52841),
        (-18.159, 0.1991, None),  # 45
        (102.685, 5.637, 1.52841),
        (-24.3769, 26.9515, None),
        (46.0838, 3.9527, 1.804),
        (180.9216, 12.34, None),
        (0.0, 23.0, 1.51633),  # 50
        (0.0, 3.0, 1.48749),
        (0.0, d52, None),  # 52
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["image_4"] = focus(lens)
print(json.dumps(out))

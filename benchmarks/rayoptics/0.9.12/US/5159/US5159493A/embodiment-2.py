"""Camera lens, 18 elements, 9.7 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 18
EPD = 0.49  # no value depends on it

POSITIONS = {  # object distance, d8, d15, d35
    1: (1e10, 3.26, 66.8, 16.0),
    2: (450.0, 7.16, 62.28, 16.62),
}


def rows(d8, d15, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (139.909, 3.5, 1.7762),  # 1
        (67.342, 14.5, None),
        (195.911, 12.2, 1.51825),
        (-315.719, 0.2, None),
        (92.159, 2.4, 1.88814),  # 5
        (43.992, 8.7, None),
        (101.956, 2.3, 1.82548),
        (61.819, d8, None),
        (45.618, 12.0, 1.63509),
        (-314.075, 0.3, None),  # 10
        (83.874, 2.1, 1.88814),
        (29.637, 6.5, None),
        (104.71, 10.5, 1.81264),
        (-36.407, 2.1, 1.88814),
        (63.906, d15, None),  # 15
        (-1305.9, 2.0, 1.72309),
        (26.669, 11.0, 1.7231),
        (-244.808, 15.6, None),
        (-34.922, 5.7, 1.88814),
        (-934.482, 0.8, None),  # 20
        (461.757, 9.5, 1.49845),
        (-46.269, 0.2, None),
        (-820.558, 8.8, 1.49845),
        (-67.528, 0.2, None),
        (7538.9, 2.2, 1.85649),  # 25
        (88.227, 11.0, 1.48915),
        (-88.224, 0.2, None),
        (114.166, 2.3, 1.85649),
        (56.804, 11.8, 1.48915),
        (-145.041, 0.2, None),  # 30
        (62.986, 10.7, 1.71615),
        (-518.147, 2.0, None),
        (0.0, 50.5, 1.69979),
        (0.0, 18.5, 1.51872),
        (0.0, d35, None),  # 35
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

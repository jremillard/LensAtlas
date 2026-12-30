"""Wide-angle lens, 12 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (196.079, 24.51, 1.6228),  # 1
    (509.128, 0.49, None),
    (135.784, 5.882, 1.78472),
    (54.412, 18.137, None),
    (94.921, 5.882, 1.713),  # 5
    (50.735, 18.137, None),
    (357.843, 15.686, 1.74),
    (-117.647, 6.863, 1.76684),
    (54.902, 24.51, 1.64831),
    (4411.767, 0.49, None),  # 10
    (160.784, 16.176, 1.68893),
    (-441.177, 7.353, None),
    (-418.058, 16.176, 1.62041),
    (-82.787, 13.235, None),
    (-111.765, 23.039, 1.77279),  # 15
    (-79.902, 6.863, 1.78472),
    (256.373, 3.922, None),
    (-367.647, 10.784, 1.62041),
    (-84.101, 0.49, None),
    (563.726, 13.725, 1.62041),  # 20
    (-149.932, 185.468024, None),  # 21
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

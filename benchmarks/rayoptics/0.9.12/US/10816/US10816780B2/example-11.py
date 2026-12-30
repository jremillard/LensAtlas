"""Fisheye projection lens with an image inside, 18 elements, 0.8914 mm, f/2.0811. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.045  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.428, 0.7, 2.001),  # 1
    (3.3364, 1.0639, None),
    (4.4432, 0.5, 2.001),
    (1.7913, 1.1016, None),
    (32.2228, 1.4, 1.8042),  # 5
    (-1.1678, 1.5, 1.74446),
    (-31.3933, 0.5085, None),
    (-5.328, 1.6036, 1.8042),
    (-3.1942, 0.15, None),
    (-59.4974, 1.6382, 1.8042),  # 10
    (-5.7631, 0.903, None),
    (-3.7649, 0.5, 1.62004),
    (-5.2614, 1.3658, None),
    (24.599, 1.5, 1.8467),
    (-21.0082, 23.6491, None),  # 15
    (57.6409, 1.5, 1.8117),
    (-21.7313, 4.0719, None),
    (-6.1725, 1.0, 1.72915),
    (26.4806, 2.5, 1.71826),
    (-8.8984, 2.8756, None),  # 20
    (6.4599, 1.7569, 1.80391),
    (86.9407, 2.766, None),
    (-20.9957, 0.5, 1.76551),
    (4.0268, 0.4569, None),
    (21.7354, 1.4071, 1.72914),  # 25
    (-2.5321, 0.5, 1.80927),
    (-21.0342, 0.15, None),
    (0.0, 0.15, None),
    (4.9632, 0.5, 1.81082),
    (3.6716, 1.4506, 1.487),  # 30
    (-9.4202, 0.9743, None),
    (9.8612, 2.0, 1.68517),
    (17.3112, 1.0, None),
    (0.0, 3.6, 1.5168),
    (0.0, 0.4495, None),  # 35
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


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))

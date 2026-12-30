"""Endoscope objective, 45 elements, 4 mm, f/6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 65
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K
    3: (-0.2024,),
    4: (-0.2024,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.54, 1.769),  # 1
    (0.0, 0.27, None),
    (0.0, 1.63, 1.80625),
    (1.022, 0.72, None),
    (0.0, 14.5, 1.883),  # 5
    (-8.28, 1.83, None),
    (26.096, 2.62, 1.72047),
    (5.403, 3.63, 1.618),
    (-10.919, 7.06, None),
    (-3.981, 0.8, 1.71736),  # 10
    (5.778, 2.24, 1.883),
    (-11.851, 0.8, None),
    (17.8, 3.64, 1.7725),
    (195.508, 7.2, None),
    (0.0, 5.03, None),  # 15
    (19.696, 29.78, 1.7725),
    (0.0, 0.81, None),
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),
    (-15.28, 2.62, None),  # 20
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),
    (0.0, 29.78, 1.7725),
    (-19.696, 5.03, None),  # 25
    (0.0, 5.03, None),
    (19.696, 29.78, 1.7725),
    (0.0, 0.81, None),
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),  # 30
    (-15.28, 2.62, None),
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),
    (0.0, 29.78, 1.7725),  # 35
    (-19.696, 5.03, None),
    (0.0, 5.03, None),
    (19.696, 29.78, 1.7725),
    (0.0, 0.81, None),
    (25.555, 6.02, 1.497),  # 40
    (-8.033, 2.75, 1.7725),
    (-15.28, 2.62, None),
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),  # 45
    (0.0, 29.78, 1.7725),
    (-19.696, 5.03, None),
    (0.0, 5.03, None),
    (19.696, 29.78, 1.7725),
    (0.0, 0.81, None),  # 50
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),
    (-15.28, 2.62, None),
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),  # 55
    (-25.555, 0.81, None),
    (0.0, 29.78, 1.7725),
    (-19.696, 5.03, None),
    (0.0, 5.03, None),
    (19.696, 29.78, 1.7725),  # 60
    (0.0, 0.81, None),
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),
    (-15.28, 1.31, None),
    (0.0, 1.31, None),  # 65
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),
    (0.0, 29.78, 1.7725),
    (-19.696, 0.95, None),  # 70
    (0.0, 3.4, 1.8061),
    (0.0, 7.9, 1.8061),
    (0.0, 3.4, 1.8061),
    (0.0, 0.22, None),
    (708.111, 5.44, 1.883),  # 75
    (-15.662, 4.87, None),
    (-8.283, 1.52, 2.0033),
    (33.398, 10.04, 1.804),
    (-13.096, 0.23, None),
    (2041.51, 4.03, 1.497),  # 80
    (-34.812, 7.34, None),
    (0.0, 4.08, 1.76819),
    (0.0, 4.08, None),
    (0.0, 0.95, 1.7682),
    (0.0, 0.14, None),  # 85
    (0.0, 4.08, 1.8061),
    (0.0, 7.26, 1.8061),
    (0.0, 4.08, 1.8061),
    (0.0, 0.39, None),
    (16.318, 4.08, 1.497),  # 90
    (-147.835, 0.41, None),
    (10.228, 4.19, 1.497),
    (12.274, 3.16, None),
    (-47.057, 0.95, 1.69895),
    (8.537, 3.78, None),  # 95
    (19.153, 8.16, 1.83481),
    (-46.376, 20.77, None),
    (0.0, 1.07, 1.52113),
    (0.0, 0.68, None),
    (0.0, 0.53, 1.51633),  # 100
    (0.0, 1.09, None),  # 101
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
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

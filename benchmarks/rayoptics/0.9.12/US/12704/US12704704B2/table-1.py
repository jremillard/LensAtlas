"""Dry microscope objective for scanning, 10x, NA 0.95, with its own image at 200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.49  # no value depends on it
DISTANCE = 59.61  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-29.979, 4.063, 1.638),  # 1
    (-26.122, 5.351, 1.488),
    (-62.246, 20.317, None),
    (20.872, 6.694, 2.003),
    (14.366, 12.936, None),  # 5
    (-18.113, 1.625, 1.613),
    (35.512, 10.746, 1.569),
    (-26.862, 0.888, None),
    (213.454, 1.474, 1.558),
    (33.083, 10.658, 1.728),  # 10
    (-222.471, 0.557, None),
    (142.402, 14.9, 1.569),
    (-27.102, 1.0, 1.613),
    (-53.143, 0.433, None),
    (107.303, 12.568, 1.497),  # 15
    (-27.221, 1.0, 1.638),
    (-112.216, 0.962, None),
    (23.244, 10.344, 1.569),
    (-1231.237, 1.0, 1.855),
    (19.168, 5.698, 1.569),  # 20
    (74.601, 0.206, None),
    (12.168, 7.337, 1.755),
    (10.368, 2.766, None),
    (8.315, 5.582, 1.883),
    (11.242, 1.096, None),  # 25
    (0.0, 0.188, 1.523),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Stereo endoscope that splits the light behind the relay lenses, third embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.071  # no value depends on it
DISTANCE = 10.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.51633),  # 1
    (0.0, 0.1, None),
    (0.0, 0.2, 1.64769),
    (0.6637, 0.3, None),
    (0.0, 3.1135, 1.883),  # 5
    (-1.6884, 0.3, None),
    (-1.8348, 0.4, 1.59551),
    (3.6295, 1.0, 1.788),
    (-5.0327, 0.2, None),
    (3.4858, 1.7, 1.7725),  # 10
    (-6.4317, 0.5, None),
    (-1.7123, 0.45, 1.80518),
    (0.0, 1.3, 1.51633),
    (-1.993, 1.5, None),
    (0.0, 2.7, None),  # 15
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),  # 20
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),
    (0.0, 2.7, None),
    (8.3956, 9.6653, 1.7725),  # 25
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),  # 30
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),
    (0.0, 2.7, None),
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),  # 35
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),  # 40
    (-8.3956, 2.7, None),
    (0.0, 2.7, None),
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),  # 45
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),  # 50
    (0.0, 2.7, None),
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),  # 55
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),  # 59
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

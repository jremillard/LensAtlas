"""Rigid endoscope, complete, 87 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.7, 1.769),  # 1
    (0.0, 0.2, None),
    (4.245, 0.93, 1.8061),
    (1.011, 1.46, None),
    (0.0, 5.25, 1.8061),  # 5
    (0.0, 0.0, 1.8061),
    (0.0, 10.01, 1.8061),
    (-6.225, 0.96, None),
    (-20.942, 1.34, 1.834),
    (15.378, 3.0, 1.497),  # 10
    (-7.897, 5.82, None),
    (22.118, 2.66, 1.84666),
    (6.545, 9.64, 1.497),
    (-14.451, 6.68, None),
    (0.0, 6.03, None),  # 15
    (17.749, 27.45, 1.58913),
    (0.0, 2.78, None),
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),  # 20
    (-16.392, 3.69, None),
    (0.0, 3.69, None),
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),  # 25
    (-21.527, 2.78, None),
    (0.0, 27.45, 1.58913),
    (-17.749, 6.03, None),
    (0.0, 6.03, None),
    (17.749, 27.45, 1.58913),  # 30
    (0.0, 2.78, None),
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),
    (-16.392, 3.69, None),  # 35
    (0.0, 3.69, None),
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),
    (-21.527, 2.78, None),  # 40
    (0.0, 27.45, 1.58913),
    (-17.749, 6.03, None),
    (0.0, 6.03, None),
    (17.749, 27.45, 1.58913),
    (0.0, 2.78, None),  # 45
    (21.527, 3.38, 1.43875),
    (-8.888, 0.8, 1.63387),
    (-8.671, 4.73, 1.80625),
    (-16.392, 3.69, None),
    (0.0, 3.69, None),  # 50
    (16.392, 4.73, 1.80625),
    (8.671, 0.8, 1.63387),
    (8.888, 3.38, 1.43875),
    (-21.527, 2.78, None),
    (0.0, 27.45, 1.58913),  # 55
    (-17.749, 6.03, None),
    (0.0, 16.18, None),
    (33.647, 4.14, 1.43875),
    (-23.882, 2.17, None),
    (224.243, 1.49, 1.834),  # 60
    (13.762, 8.87, 1.58913),
    (-19.905, 5.36, None),
    (0.0, 3.0, 1.76819),
    (0.0, 10.5, None),  # 64
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["fOB"] = focal_length(build(ROWS[0:14]))
out["z1"] = None  # this program cannot calculate it
print(json.dumps(out))

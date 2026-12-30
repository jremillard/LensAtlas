"""Telescope with image stabilizer, 12 x 20. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (108.6172, 3.0, 1.58913),  # 1
    (-46.2598, 1.0, 1.62004),
    (-494.442, 11.97135, None),
    (43.62804, 1.0, 1.6727),
    (27.08974, 3.0, 1.67),  # 5
    (429.718, 12.22934, None),
    (-800.0, 2.0, 1.6727),
    (-33.3302, 1.0, 1.67),
    (35.27626, 15.0, None),
    (0.0, 50.0, 1.56883),  # 10
    (0.0, 1.2, None),
    (0.0, 41.0, 1.56883),
    (0.0, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (31.53715, 6.65991, None),  # 15
    (0.0, 8.011748, None),
    (-90.0, 4.0, 1.5168),
    (-18.8259, 0.2, None),
    (193.0207, 1.5, 1.84666),
    (18.62844, 6.0, 1.6968),  # 20
    (-35.0506, 0.2, None),
    (17.5, 4.0, 1.62041),
    (133403.0, 13.97049, None),
    (0.0, 0.0, None),  # 24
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
out["f_objective"] = focal_length(build(ROWS[0:13]))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Relay lens chain for rigid endoscopes, seventh embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (51.1053, 3.0, 1.883),  # 1
    (-51.1053, 27.5, None),
    (26.3094, 3.0, 1.7725),
    (-26.3094, 27.5, None),
    (51.1053, 3.0, 1.883),  # 5
    (-51.1053, 4.0, None),
    (0.0, 4.0, None),
    (51.1053, 3.0, 1.883),
    (-51.1053, 27.5, None),
    (26.3094, 3.0, 1.7725),  # 10
    (-26.3094, 27.5, None),
    (51.1053, 3.0, 1.883),
    (-51.1053, 4.0, None),
    (0.0, 4.0, None),
    (51.1053, 3.0, 1.883),  # 15
    (-51.1053, 25.3913, None),
    (68.257, 3.0, 1.58913),
    (-6.9277, 1.0, 1.84666),
    (-14.8299, 0.5, None),
    (0.0, 0.5, None),  # 20
    (14.8299, 1.0, 1.84666),
    (6.9277, 3.0, 1.58913),
    (-68.257, 25.3913, None),
    (51.1053, 3.0, 1.883),
    (-51.1053, 4.0, None),  # 25
    (0.0, 0.0, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))

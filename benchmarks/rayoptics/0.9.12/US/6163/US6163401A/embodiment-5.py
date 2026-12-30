"""Relay lens chain for rigid endoscopes, fifth embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (21.3588, 48.0, 1.6968),  # 1
    (-30.0463, 1.0, None),
    (97.2779, 4.0, 1.6968),
    (-97.2779, 1.0, None),
    (30.0463, 48.0, 1.6968),  # 5
    (-21.3588, 4.0, None),
    (0.0, 4.0, None),
    (21.3588, 48.0, 1.6968),
    (-30.0463, 1.0, None),
    (97.2779, 4.0, 1.6968),  # 10
    (-97.2779, 1.0, None),
    (30.0463, 48.0, 1.6968),
    (-21.3588, 4.0, None),
    (0.0, 4.0, None),
    (20.5, 48.0239, 1.6968),  # 15
    (-8.6889, 1.0, 1.78472),
    (-19.8229, 0.5, None),
    (0.0, 0.5, None),
    (19.8229, 1.0, 1.78472),
    (8.6889, 48.0239, 1.6968),  # 20
    (-20.5, 4.0, None),
    (0.0, 0.0, None),  # 22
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

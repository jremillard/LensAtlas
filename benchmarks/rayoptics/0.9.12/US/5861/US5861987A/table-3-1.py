"""Stereo endoscope that splits the light behind the relay lenses, first embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.34  # no value depends on it
DISTANCE = 40.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.7682),  # 1
    (0.0, 0.2, None),
    (0.0, 0.8, 1.78472),
    (5.0, 1.4, None),
    (0.0, 21.57, 1.883),  # 5
    (0.0, 5.6, 1.883),
    (-8.314, 1.1, None),
    (-6.259, 1.0, 1.57501),
    (9.438, 3.5, 1.883),
    (-28.64, 0.7, None),  # 10
    (0.0, 11.5, 1.883),
    (-14.132, 1.3, None),
    (-12.955, 1.7, 1.80518),
    (5.883, 5.3, 1.48749),
    (-13.34, 0.3, None),  # 15
    (27.136, 10.2, 1.883),
    (-13.798, 1.2, 1.80518),
    (-90.667, 5.0, None),
    (0.0, 5.0, None),
    (18.75, 34.02, 1.62004),  # 20
    (-7.783, 1.98, 1.80518),
    (-24.364, 0.5, None),
    (26.158, 20.0, 1.62004),
    (-26.158, 0.5, None),
    (24.364, 1.98, 1.80518),  # 25
    (7.783, 34.02, 1.62004),
    (-18.75, 10.0, None),
    (18.75, 34.02, 1.62004),
    (-7.783, 1.98, 1.80518),
    (-24.364, 0.5, None),  # 30
    (26.158, 20.0, 1.62004),
    (-26.258, 0.5, None),
    (24.364, 1.98, 1.80518),
    (7.783, 34.02, 1.62004),
    (-18.75, 10.0, None),  # 35
    (18.75, 34.02, 1.62004),
    (-7.783, 1.98, 1.80518),
    (-24.364, 0.5, None),
    (26.158, 20.0, 1.62004),
    (-26.158, 0.5, None),  # 40
    (19.375, 3.0, 1.883),
    (0.0, 1.5, 1.72825),
    (8.682, 6.12, None),
    (12.42, 3.0, 1.7725),
    (19.072, 20.78, None),  # 45
    (16.619, 4.0, 1.883),
    (135.138, 6.0, None),  # 47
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

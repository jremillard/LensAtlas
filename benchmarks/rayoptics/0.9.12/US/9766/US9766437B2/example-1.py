"""Endoscope objective, 7 elements, f/3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.033  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (19.8, 0.29898, 2.40541),
    2: (2.97, 2.16902, 0.53537),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.396, 1.88815),  # 1
        (1.1938, 0.7619, None),
        (0.0, 0.594, 1.51965),
        (0.0, 0.1746, None),
        (-3.8364, 0.4006, 1.82017),  # 5
        (1.7474, 0.8067, 1.85504),
        (-11.0669, d7, None),
        (1.76, 0.451, 1.62409),
        (1.7806, d9, None),
        (0.0, 0.0515, None),  # 10
        (4.2331, 1.3358, 1.57124),
        (-1.1682, 0.2772, 2.01169),
        (-2.2989, 0.0495, None),
        (10.8754, 0.5384, 1.51825),
        (-2.9156, 0.5989, None),  # 15
        (0.0, 3.861, 1.73234),
        (0.0, 0.792, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

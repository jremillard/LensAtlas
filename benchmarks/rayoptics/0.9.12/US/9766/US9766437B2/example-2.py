"""Endoscope objective, 7 elements, f/3.52 to 3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.036  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (21.0, 0.3171, 2.56634),
    2: (3.15, 2.3141, 0.56934),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.42, 1.88815),  # 1
        (1.2521, 0.826, None),
        (0.0, 0.63, 1.51965),
        (0.0, 0.1817, None),
        (-4.1214, 0.428, 1.82017),  # 5
        (1.882, 0.7833, 1.85504),
        (-10.0004, d7, None),
        (1.8257, 0.4916, 1.62409),
        (1.8399, d9, None),
        (0.0, 0.1045, None),  # 10
        (5.3546, 1.4025, 1.62409),
        (-1.239, 0.294, 1.93429),
        (-3.1201, 0.0525, None),
        (12.3705, 0.554, 1.62409),
        (-3.2966, 0.6352, None),  # 15
        (0.0, 4.095, 1.73234),
        (0.0, 0.84, None),  # 17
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

"""Zoom lens, 15 elements, 36.22 to 101.307 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d28
    1: (1.531, 6.82, 10.418, 49.4769),
    2: (16.459, 1.522, 7.707, 57.39644),
    3: (27.537, 0.25, 0.6, 65.84659),
}


def rows(d5, d13, d14, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (325.502, 2.5, 1.81379),  # 1
        (50.724, 9.0, 1.51633),
        (-85.321, 0.1, None),
        (35.934, 5.2, 1.834),
        (56.505, d5, None),  # 5
        (65.784, 1.5, 1.834),
        (16.446, 3.2, None),
        (-93.764, 3.6, 1.48749),
        (-44.124, 1.0, 1.83481),
        (-77.685, 2.8, None),  # 10
        (-18.935, 1.0, 1.66259),
        (27.1, 3.0, 1.83481),
        (-45.231, d13, None),
        (0.0, d14, None),
        (28.716, 5.14, 1.48749),  # 15
        (-161.54, 2.3, None),
        (558.626, 3.3, 1.56873),
        (-64.622, 0.11, None),
        (92.049, 3.0, 1.63306),
        (-137.918, 4.25, None),  # 20
        (-24.097, 2.0, 1.82889),
        (-42.366, 0.2, None),
        (100.979, 8.16, 1.83641),
        (30.921, 3.47, None),
        (345.629, 4.0, 1.62026),  # 25
        (-56.495, 0.1, None),
        (63.594, 5.08, 1.56873),
        (-291.508, d28, None),  # 28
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f_g1"] = None  # this program cannot calculate it
out["f_g2"] = None  # this program cannot calculate it
out["f_g3"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Endoscope objective with two magnifications, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (1.747, 0.273, -0.06947339),
    2: (0.36, 1.66, -0.06493092),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2883, 1.883),  # 1
        (1.081, 0.5621, None),
        (0.0, 2.7024, 1.8061),
        (0.0, 0.3963, None),
        (-1.4938, 0.1802, 1.69895),  # 5
        (0.0, 0.7206, 1.51633),
        (-1.3784, d7, None),
        (3.4951, 1.8016, 1.755),
        (-3.1732, 0.5765, None),
        (-1.8835, 0.2883, 1.7552),  # 10
        (-4.5297, 0.1802, None),
        (9.1589, 0.8648, 1.72916),
        (28.4186, 0.0721, None),
        (0.0, d14, None),
        (0.0, 0.4468, 1.514),  # 15
        (0.0, 1.8662, None),
        (0.0, 0.5765, 1.51633),
        (0.0, 0.5765, 1.52),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

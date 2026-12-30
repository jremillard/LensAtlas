"""Laser scanning lens, 9 elements, 50 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 21.461, None),  # 1
    (-108.861, 3.0, 1.51508),
    (-68.207, 2.5, None),
    (-28.749, 2.5, 1.51508),
    (81.065, 9.8, None),  # 5
    (-121.077, 3.8, 1.51508),
    (-51.016, 1.0, None),
    (233.872, 5.5, 1.74969),
    (-75.441, 11.8, None),
    (73.191, 5.5, 1.74969),  # 10
    (-406.367, 10.4, None),
    (217.151, 4.0, 1.74969),
    (-238.979, 1.8, None),
    (68.249, 3.6, 1.74969),
    (-553.879, 4.2, None),  # 15
    (-94.861, 2.8, 1.74969),
    (29.74, 4.2, None),
    (323.347, 4.2, 1.74969),
    (-140.24, 27.536772, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

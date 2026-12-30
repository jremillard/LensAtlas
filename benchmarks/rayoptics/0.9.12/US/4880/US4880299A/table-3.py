"""Laser scanning lens, 8 elements, 50 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 22.713, None),  # 1
    (-31.047, 2.494, 1.51508),
    (76.304, 8.579, None),
    (-51.692, 3.739, 1.51508),
    (-38.767, 0.843, None),  # 5
    (196.465, 5.372, 1.74969),
    (-72.87, 11.684, None),
    (67.826, 7.319, 1.51508),
    (-256.797, 14.054, None),
    (112.614, 5.486, 1.74969),  # 10
    (-235.723, 6.599, None),
    (63.72, 4.772, 1.80094),
    (-450.816, 2.825, None),
    (-88.744, 3.522, 1.80094),
    (31.661, 2.989, None),  # 15
    (2140.319, 3.52, 1.80094),
    (-96.036, 27.341764, None),  # 17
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

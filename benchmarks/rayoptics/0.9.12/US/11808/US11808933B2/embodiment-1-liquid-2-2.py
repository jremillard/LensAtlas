"""Immersion microscope objective for many liquids, 18 mm, NA 0.3, embodiment 1, liquid with index 1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.9  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.674841, 4.0, 1.62004),  # 1
    (487.851219, 0.2, None),
    (13.249922, 5.5, 1.43875),
    (10.444724, 13.702075, None),
    (-21.397265, 3.0, 1.497),  # 5
    (10.353091, 14.556918, None),
    (0.0, 6.0, 1.43875),
    (-14.652343, 0.2, None),
    (0.0, 6.0, 1.43875),
    (-15.289491, 2.0, 1.51633),  # 10
    (21.774961, 6.0, 1.43875),
    (-38.002712, 0.2, None),
    (32.603371, 6.0, 1.43875),
    (-19.590348, 2.0, 1.51633),
    (-1035.779787, 0.2, None),  # 15
    (35.080215, 4.0, 1.65844),
    (-102.691843, 0.5, None),
    (0.0, 4.294315, 1.92286),
    (0.0, 28.925643, 1.52),  # 19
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

"""Immersion microscope objective for many liquids, 18 mm, NA 0.3, embodiment 2, liquid with index 1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.9  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.761732, 4.0, 1.6134),  # 1
    (152.716104, 0.2, None),
    (12.969019, 5.5, 1.51633),
    (10.534908, 13.702075, None),
    (-17.673147, 3.0, 1.43384),  # 5
    (9.856353, 14.556918, None),
    (77.457188, 6.0, 1.43384),
    (-14.99262, 0.2, None),
    (106.801765, 6.0, 1.43384),
    (-12.962794, 2.0, 1.51633),  # 10
    (20.533237, 6.0, 1.43384),
    (-44.996166, 0.2, None),
    (29.919704, 6.0, 1.43384),
    (-20.225265, 2.0, 1.51633),
    (-104.020825, 0.2, None),  # 15
    (46.318669, 4.0, 1.72916),
    (-402.597992, 0.5, None),
    (0.0, 8.738823, 1.43875),
    (0.0, 20.102235, 1.54),  # 19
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

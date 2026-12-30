"""Camera lens, 9 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.27339, 0.063321, 1.62299),  # 1
    (0.79256, 0.401806, None),
    (-2.85344, 0.536455, 1.63854),
    (-1.68505, 0.003623, None),
    (0.84159, 0.064771, 1.744),  # 5
    (0.62461, 0.310465, None),
    (0.92793, 0.315917, 1.744),
    (-0.6926, 0.11246, 1.67003),
    (1.85739, 0.113875, None),
    (2.96048, 0.180268, 1.70181),  # 10
    (-1.86261, 0.125539, None),
    (-0.83832, 0.067324, 1.84666),
    (1.79315, 0.060112, None),
    (-3.02071, 0.106456, 1.713),
    (-0.84727, 0.026605, None),  # 15
    (-45.4622, 0.130335, 1.78831),
    (-1.163478, 1.259, None),  # 17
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

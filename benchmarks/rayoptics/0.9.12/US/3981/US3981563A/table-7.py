"""Camera lens, 11 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.9788, 0.185, 1.6968),  # 1
    (9.6129, 0.0039, None),
    (1.7958, 0.0818, 1.618),
    (0.5577, 0.2531, None),
    (1.7907, 0.06, 1.61762),  # 5
    (0.6315, 0.1404, None),
    (19.2253, 0.2017, 1.76182),
    (-5.3552, 0.005, None),
    (1.1379, 0.0633, 1.7745),
    (0.6569, 0.1039, None),  # 10
    (0.912, 0.2986, 1.70154),
    (-12.0444, 0.02, None),
    (4.9086, 0.1064, 1.5725),
    (-2.537, 0.1535, None),
    (7.7947, 0.0678, 1.80518),  # 15
    (1.2044, 0.0807, None),
    (35.2347, 0.1194, 1.618),
    (-0.8918, 0.0039, None),
    (-7.117, 0.05, 1.7995),
    (1.0228, 0.2, 1.60311),  # 20
    (-1.0394, 1.75, None),  # 21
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

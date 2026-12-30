"""Camera lens, 10 elements, 1 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.249, 0.105, 1.691),  # 1
    (1.127, 0.399, None),
    (2.382, 0.263, 1.717),
    (16.5, 0.005, None),
    (1.536, 0.06, 1.713),  # 5
    (0.706, 0.362, None),
    (-5.772, 0.574, 1.669),
    (-0.864, 0.126, 1.805),
    (-1.662, 0.007, None),
    (1.409, 0.059, 1.713),  # 10
    (0.462, 0.077, None),
    (0.743, 0.589, 1.622),
    (-0.716, 0.148, None),
    (-0.815, 0.144, 1.805),
    (2.635, 0.059, None),  # 15
    (-1.482, 0.134, 1.504),
    (-0.545, 0.003, None),
    (-3.803, 0.107, 1.603),
    (-1.064, 1.928, None),  # 19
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

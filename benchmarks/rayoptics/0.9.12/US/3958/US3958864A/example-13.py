"""Camera lens, 9 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.26535, 0.05552, 1.61765),  # 1
    (0.76789, 0.379649, None),
    (-2.33423, 0.408954, 1.66446),
    (-1.59449, 0.011632, None),
    (0.86457, 0.07434, 1.744),  # 5
    (0.64179, 0.310552, None),
    (1.06323, 0.312497, 1.744),
    (-0.69612, 0.178818, 1.6393),
    (2.6979, 0.170137, None),
    (6.25996, 0.150346, 1.72),  # 10
    (-1.33957, 0.086596, None),
    (-0.84073, 0.193366, 1.80518),
    (1.86314, 0.073888, None),
    (-4.21844, 0.107048, 1.713),
    (-1.01593, 0.00184, None),  # 15
    (44.35558, 0.128783, 1.78831),
    (-1.30095, 1.2709, None),  # 17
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

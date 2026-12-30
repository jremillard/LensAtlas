"""Camera lens, 9 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.66056, 0.055207, 1.63854),  # 1
    (0.74984, 0.383671, None),
    (-2.25474, 0.412143, 1.66446),
    (-1.59625, 0.001736, None),
    (1.05161, 0.079859, 1.744),  # 5
    (0.72856, 0.246869, None),
    (1.10591, 0.312492, 1.744),
    (-0.75526, 0.238189, 1.60562),
    (5.66375, 0.173607, None),
    (4.69746, 0.207287, 1.72),  # 10
    (-1.4642, 0.06111, None),
    (-0.89762, 0.269785, 1.80518),
    (1.67871, 0.071526, None),
    (-4.37108, 0.099998, 1.713),
    (-1.0823, 0.003472, None),  # 15
    (-25.2987, 0.105206, 1.78831),
    (-1.25886, 1.2687, None),  # 17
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

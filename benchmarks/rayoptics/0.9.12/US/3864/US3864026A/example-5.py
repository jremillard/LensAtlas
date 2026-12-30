"""Camera lens, 12 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.472, 0.205, 1.623),  # 1
    (1.778, 0.932, None),
    (4.039, 0.139, 1.691),
    (1.804, 0.656, None),
    (10.15, 0.342, 1.785),  # 5
    (-9.043, 0.008, None),
    (2.859, 0.168, 1.713),
    (1.277, 0.457, None),
    (2.423, 0.915, 1.713),
    (-1.324, 0.223, 1.564),  # 10
    (-3.813, 0.004, None),
    (1.74, 0.048, 1.788),
    (0.501, 0.223, None),
    (1.715, 0.368, 1.785),
    (-8.66, 0.049, None),  # 15
    (0.0, 0.053, 1.522),
    (0.0, 0.047, None),
    (-58.72, 0.177, 1.465),
    (-0.713, 0.106, None),
    (-1.551, 0.51, 1.785),  # 20
    (2.304, 0.079, None),
    (-2.604, 0.165, 1.465),
    (-0.824, 0.004, None),
    (13.34, 0.182, 1.465),
    (-1.443, 2.357, None),  # 25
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

"""Wide-angle lens, 9 elements, 3.07 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.15  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (27.841, 1.5, 1.97852),  # 1
    (12.152, 10.68, None),
    (750.045, 0.98, 1.879),
    (11.02, 20.94, None),
    (0.0, 10.1, 2.00087),  # 5
    (0.0, 1.5, None),
    (-176.024, 2.7, 1.61323),
    (-22.709, 2.38, None),
    (19.994, 0.5, 1.88604),
    (5.494, 2.15, 1.78146),  # 10
    (14.778, 2.05, None),
    (0.0, 2.55, None),
    (0.0, 10.44, 2.00174),
    (0.0, 1.0, None),
    (15.049, 4.55, 1.49438),  # 15
    (-8.374, 0.8, 1.89998),
    (-12.286, 2.48, None),
    (14.185, 0.8, 1.99681),
    (7.624, 4.03, 1.49552),
    (750.0, 17.46, None),  # 20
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

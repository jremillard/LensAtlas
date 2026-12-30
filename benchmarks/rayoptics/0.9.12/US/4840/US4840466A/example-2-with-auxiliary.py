"""Camera lens, 8 elements, 200 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (47.16, 5.0, 1.51633),  # 1
    (30.25, 15.95, None),
    (49.47, 16.67, 1.804),
    (-73.6, 5.36, 1.60717),
    (-641.62, 2.67, None),  # 5
    (-102.27, 4.29, 1.74077),
    (58.87, 3.54, None),
    (-209.65, 16.67, 1.804),
    (-47.63, 4.17, None),
    (0.0, 6.25, None),  # 10
    (-221.73, 7.92, 1.68893),
    (-45.2, 4.37, None),
    (-38.74, 3.33, 1.883),
    (144.38, 0.42, None),
    (80.97, 10.42, 1.53256),  # 15
    (-375.56, 126.302916, None),  # 16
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

"""Wide-angle lens, 11 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (354.16, 18.54, 1.6968),  # 1
    (1036.22, 0.49, None),
    (120.38, 5.83, 1.7725),
    (58.41, 20.73, None),
    (96.61, 5.87, 1.618),  # 5
    (58.64, 11.02, None),
    (99.73, 5.83, 1.618),
    (59.63, 23.64, None),
    (163.63, 44.85, 1.80518),
    (-356.38, 14.56, None),  # 10
    (538.87, 12.86, 1.6968),
    (-132.15, 0.49, None),
    (-428.65, 19.03, 1.80518),
    (142.67, 5.83, None),
    (2709.46, 5.87, 1.80518),  # 15
    (163.98, 16.26, 1.48749),
    (-80.29, 0.49, None),
    (-123.78, 6.6, 1.804),
    (-123.65, 0.49, None),
    (-22163.88, 9.71, 1.79952),  # 20
    (-227.99, 178.499631, None),  # 21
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

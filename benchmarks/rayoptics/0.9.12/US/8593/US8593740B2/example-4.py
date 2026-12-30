"""Camera lens, 11 elements, 50.709 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.852, 9.68, 1.83481),  # 1
    (26.581, 3.83, None),
    (56.498, 4.31, 1.84666),
    (22.887, 7.76, None),
    (89.771, 8.68, 1.70154),  # 5
    (-38.728, 9.67, 1.48749),
    (35.91, 10.0, 1.6935),
    (183.36, 2.91, None),
    (-60.124, 4.08, 1.62041),
    (-28.18, 12.1, None),  # 10
    (0.0, 7.91, None),
    (29.271, 4.99, 1.84666),
    (36.134, 6.74, None),
    (-357.31, 1.3, 1.69895),
    (24.245, 13.0, 1.497),  # 15
    (-18.299, 1.59, 1.7),
    (-38.147, 0.2, None),
    (-98.268, 2.7, 1.83481),
    (-59.786, 61.47671, None),  # 19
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

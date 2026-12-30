"""Camera lens, 6 elements, 25.78 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (22.56, 4.18, 1.78826),  # 1
    (-175.06, 0.09, None),
    (20.95, 4.01, 1.84013),
    (29.72, 1.55, None),
    (-41.62, 0.99, 1.70025),  # 5
    (12.39, 4.33, None),
    (0.0, 3.03, None),
    (-21.79, 0.99, 1.78194),
    (31.57, 4.67, 1.84114),
    (-16.65, 0.08, None),  # 10
    (23.11, 2.7, 1.84108),
    (163.85, 0.0, None),
    (0.0, 5.0, 1.5168),
    (0.0, 11.244524, None),  # 14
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

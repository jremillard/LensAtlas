"""Camera lens, 9 elements, 28.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (54.6, 5.7, 1.487),  # 1
    (937.48, 0.3, None),
    (28.64, 2.8, 1.487),
    (11.392, 4.474, None),
    (28.64, 2.0, 1.517),  # 5
    (15.99, 13.502, None),
    (41.45, 3.2, 1.689),
    (840.7, 3.342, None),
    (-70.75, 2.164, 1.805),
    (106.03, 1.9, None),  # 10
    (-71.649, 4.549, 1.804),
    (-21.22, 4.098, None),
    (48.14, 2.7, 1.741),
    (35.43, 1.212, None),
    (53.96, 9.159, 1.639),  # 15
    (-20.43, 2.7, 1.805),
    (-44.19, 39.2, None),  # 17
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

"""Camera lens, 9 elements, 35 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.6, 7.0, 1.487),  # 1
    (170.29, 0.3, None),
    (34.231, 2.985, 1.487),
    (11.567, 6.0, None),
    (67.235, 2.0, 1.569),  # 5
    (25.201, 6.171, None),
    (46.077, 3.2, 1.806),
    (-644.608, 7.931, None),
    (-34.424, 2.358, 1.762),
    (-829.911, 1.35, None),  # 10
    (-47.763, 4.832, 1.757),
    (-19.289, 4.7, None),
    (41.514, 3.0, 1.667),
    (35.544, 1.9, None),
    (64.725, 8.0, 1.717),  # 15
    (-22.414, 2.7, 1.805),
    (-56.648, 39.56, None),  # 17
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

"""Camera lens, 13 elements, 17.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (37.743, 2.5, 1.804),  # 1
    (20.766, 6.0, None),
    (41.809, 2.5, 1.804),
    (21.723, 7.79, None),
    (41.399, 5.04, 1.834),  # 5
    (-101.957, 0.1, None),
    (29.194, 1.5, 1.62),
    (11.671, 3.58, None),
    (118.52, 1.2, 1.804),
    (15.54, 12.8, 1.487),  # 10
    (-15.075, 1.37, None),
    (-20.838, 1.2, 1.64),
    (11.454, 5.18, 1.62),
    (-55.089, 0.8, None),
    (22.705, 7.17, 1.613),  # 15
    (-43.192, 6.82, 1.805),
    (37.393, 1.57, None),
    (-194.603, 1.2, 1.805),
    (24.209, 4.84, 1.569),
    (-19.91, 0.1, None),  # 20
    (371.888, 2.95, 1.804),
    (-41.912, 39.62, None),  # 22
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

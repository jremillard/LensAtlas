"""Camera lens, 13 elements, 17.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (35.647, 2.5, 1.804),  # 1
    (20.288, 6.11, None),
    (41.245, 2.5, 1.804),
    (20.88, 5.94, None),
    (39.486, 5.53, 1.834),  # 5
    (-105.466, 0.1, None),
    (29.517, 1.5, 1.62),
    (11.158, 3.63, None),
    (97.566, 1.2, 1.804),
    (19.393, 12.61, 1.487),  # 10
    (-14.625, 1.02, None),
    (-20.31, 1.2, 1.64),
    (13.872, 4.27, 1.62),
    (-48.039, 2.73, None),
    (31.169, 7.98, 1.613),  # 15
    (-52.351, 6.8, 1.805),
    (52.273, 1.1, None),
    (-56.801, 1.2, 1.805),
    (32.257, 4.9, 1.569),
    (-19.412, 0.1, None),  # 20
    (167.539, 3.29, 1.804),
    (-39.382, 39.62, None),  # 22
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

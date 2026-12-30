"""Wide-angle lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (339.72, 49.41, 1.64),  # 1
    (952.881, 0.49, None),
    (218.581, 9.95, 1.7432),
    (93.059, 32.61, None),
    (162.58, 8.74, 1.51821),  # 5
    (76.282, 24.31, None),
    (213.538, 8.74, 1.7432),
    (97.733, 13.345, None),
    (0.0, 7.28, 1.5168),
    (0.0, 13.345, None),  # 10
    (202.478, 81.34, 1.7847),
    (-272.635, 28.77, None),
    (857.551, 33.97, 1.64),
    (-126.036, 4.85, 1.84666),
    (276.629, 14.56, None),  # 15
    (-766.797, 17.62, 1.51821),
    (-124.736, 0.49, None),
    (5992.735, 17.96, 1.7432),
    (-233.291, 1.7432, None),
    (5117.276, 13.54, 1.6968),  # 20
    (-384.364, 193.146, None),  # 21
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

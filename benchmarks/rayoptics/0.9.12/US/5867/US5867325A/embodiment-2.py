"""Wide-angle zoom lens for a compact camera, 10 elements, 28.9577 to 81.0813 mm, f/3.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d19
    1: (19.0243, 10.403, 13.2561),
    2: (10.3967, 6.9591, 27.5897),
    3: (1.9305, 4.4088, 55.6423),
}


def rows(d4, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-305.9674, 1.416, 1.79668),  # 1
        (17.3432, 4.707, None),
        (23.4997, 3.861, 1.80458),
        (60.5091, d4, None),
        (28.2215, 3.861, 1.58913),  # 5
        (-33.3708, 1.287, 1.86074),
        (-71.4381, 2.574, None),
        (15.2185, 2.831, 1.58913),
        (52.5879, 1.287, None),
        (-68.6486, 1.287, 1.84042),  # 10
        (12.5237, 3.827, 1.5168),
        (-71.712, 0.257, None),
        (239.3287, 1.965, 1.6968),
        (-41.9365, 0.644, None),
        (0.0, d15, None),  # 15
        (-35.9648, 2.573, 1.74),
        (-18.916, 3.846, None),
        (-12.0798, 1.544, 1.78797),
        (-55.2593, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

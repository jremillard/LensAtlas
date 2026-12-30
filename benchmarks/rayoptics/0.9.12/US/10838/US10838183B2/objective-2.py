"""Microscope objective 40x NA 0.93, 13 elements, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d14, d17, d21, d22
    1: (0.749, 0.771, 0.412, 0.17),
    2: (0.33, 1.19, 0.441, 0.11),
    3: (1.19, 0.33, 0.383, 0.23),
}


def rows(d14, d17, d21, d22):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (7.0354, 2.152, 1.7434),  # 1
        (11.0502, 0.893, None),
        (8.5, 1.139, 1.48915),
        (4.6923, 4.57, None),
        (-7.4458, 1.0, 1.83945),  # 5
        (6.494, 4.859, 1.43986),
        (-12.5725, 0.3, None),
        (29.839, 4.019, 1.43986),
        (-7.3633, 1.55, 1.48915),
        (10.5608, 6.821, 1.43986),  # 10
        (-11.828, 0.3, None),
        (10.4133, 6.717, 1.43986),
        (-15.5448, 1.5, 1.61664),
        (-85.7763, d14, None),
        (14.336, 3.819, 1.43986),  # 15
        (-12.9024, 1.2, 1.64132),
        (45.6337, d17, None),
        (5.4784, 2.453, 1.57098),
        (6.7497, 0.2, None),
        (3.173, 3.47, 1.77621),  # 20
        (2.9851, d21, None),
        (0.0, d22, 1.52626),
        (0.0, 0.0, None),  # 23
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Water immersion microscope objective with correction ring, 40x, NA 1.2, second form. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d6, d16, d21, d22
    1: (0.106, 0.316, 0.303, 0.14),
    2: (0.183, 0.239, 0.281, 0.17),
    3: (0.241, 0.181, 0.266, 0.19),
}


def rows(d6, d16, d21, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.312, 2.07, 1.72539),  # 1
        (9.039, 1.0, 1.59446),
        (4.371, 4.4036, None),
        (-4.94, 0.9, 1.64132),
        (22.548, 5.869, 1.43985),  # 5
        (-6.895, d6, None),
        (10.592, 4.554, 1.43985),
        (-51.212, 0.159, None),
        (865.32, 0.95, 1.73234),
        (7.717, 7.65, 1.43985),  # 10
        (-7.885, 0.95, 1.75844),
        (-16.908, 0.06, None),
        (16.078, 4.15, 1.48794),
        (-17.277, 0.95, 1.64132),
        (9.858, 6.0, 1.51976),  # 15
        (-14.227, d16, None),
        (6.876, 3.154, 1.59446),
        (18.04, 0.06, None),
        (3.76, 3.735, 1.88815),
        (0.918, 0.82, 1.46008),  # 20
        (0.0, d21, 1.33419),
        (0.0, d22, 1.52559),  # 22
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))

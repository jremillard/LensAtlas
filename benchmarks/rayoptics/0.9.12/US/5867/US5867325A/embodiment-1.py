"""Wide-angle zoom lens for a compact camera, 10 elements, 28.8 to 80.6862 mm, f/3.54 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d19
    1: (19.1553, 9.7465, 12.9019),
    2: (10.2316, 6.843, 25.7915),
    3: (1.9211, 4.4726, 51.8792),
}


def rows(d4, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (998.8858, 1.409, 1.79668),  # 1
        (17.5826, 4.681, None),
        (21.8995, 3.842, 1.80458),
        (43.0166, d4, None),
        (27.7367, 3.842, 1.5168),  # 5
        (-26.015, 1.281, 1.86074),
        (-43.9216, 2.561, None),
        (13.8897, 3.051, 1.58913),
        (76.7671, 0.837, None),
        (-86.9191, 1.025, 1.80384),  # 10
        (14.9793, 0.897, None),
        (26.704, 4.007, 1.62606),
        (-14.4413, 1.281, 1.79668),
        (-25.3154, 0.64, None),
        (0.0, d15, None),  # 15
        (-54.3114, 2.305, 1.58144),
        (-19.4416, 4.07, None),
        (-12.6007, 1.537, 1.77279),
        (-104.8258, d19, None),  # 19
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

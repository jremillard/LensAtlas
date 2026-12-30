"""Projection zoom lens, 17 elements, 65.52 to 45.233 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17, d19, d23, d40
    1: (35.196, 0.564, 102.937, 2.526, 0.81),
    2: (84.415, 0.503, 50.594, 5.712, 0.175),
    3: (129.779, 1.442, 2.5, 7.502, 0.433),
}


def rows(d13, d17, d19, d23, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (192.444, 13.139, 1.5168),
        (-23435.669, 6.0, None),
        (164.864, 8.94, 1.618),
        (69.702, 15.484, None),  # 5
        (-857.317, 7.303, 1.497),
        (92.158, 13.831, None),
        (-144.99, 6.459, 1.72916),
        (142.276, 24.072, None),
        (321.398, 4.622, 1.6727),  # 10
        (135.287, 1.969, None),
        (143.482, 17.237, 1.6968),
        (-116.963, d13, None),
        (-94.796, 5.363, 1.51742),
        (182.488, 4.592, None),  # 15
        (607.818, 8.698, 1.497),
        (-141.441, d17, None),
        (177.093, 13.038, 1.497),
        (-123.955, d19, None),
        (-239.74, 3.185, 1.497),  # 20
        (81.197, 1.437, None),
        (78.796, 6.19, 1.8061),
        (719.626, d23, None),
        (0.0, 69.418, None),
        (-59.423, 2.93, 1.883),  # 25
        (198.306, 2.573, None),
        (353.506, 8.17, 1.497),
        (-84.919, 0.7, None),
        (184.483, 12.664, 1.497),
        (-76.07, 0.7, None),  # 30
        (215.491, 3.992, 1.7433),
        (78.702, 2.467, None),
        (87.258, 11.072, 1.497),
        (-262.726, 0.7, None),
        (111.127, 7.11, 1.497),  # 35
        (0.0, 19.0, None),
        (0.0, 116.5, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, d40, None),  # 40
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

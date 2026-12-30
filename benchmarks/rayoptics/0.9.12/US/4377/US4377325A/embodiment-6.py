"""Zoom lens, 10 elements, 102.69 to 193.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (1.255, 48.139, 24.332, 97.479512),
    2: (26.486, 22.908, 49.563, 97.263798),
    3: (47.188, 2.206, 70.265, 96.979389),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (112.279, 3.0, 1.64769),  # 1
        (65.37, 6.0, 1.6516),
        (310.971, d3, None),
        (-303.957, 2.0, 1.51633),
        (95.796, 4.0, None),  # 5
        (-72.999, 2.0, 1.691),
        (120.852, 4.81, 1.68893),
        (-123.895, d8, None),
        (173.609, 1.92, 1.78472),
        (59.603, 8.0, 1.691),  # 10
        (-113.364, d11, None),
        (32.184, 5.05, 1.63854),
        (62.499, 5.72, None),
        (-2741.179, 3.4, 1.56732),
        (32.061, 5.89, None),  # 15
        (87.089, 5.45, 1.61484),
        (-270.876, d17, None),  # 17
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

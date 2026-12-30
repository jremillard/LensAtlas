"""Zoom lens, 12 elements, 72 to 145 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d13, d21
    1: (7.664, 34.522, 6.6, 80.29081),
    2: (25.864, 16.322, 24.8, 80.25658),
    3: (39.514, 2.672, 38.45, 80.255531),
}


def rows(d3, d8, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (148.243, 2.7, 1.7552),  # 1
        (63.55, 10.5, 1.66672),
        (-328.059, d3, None),
        (-116.516, 2.0, 1.60311),
        (88.058, 3.2, None),  # 5
        (-134.676, 2.0, 1.60311),
        (46.494, 4.0, 1.7552),
        (203.229, d8, None),
        (-586.221, 4.0, 1.60311),
        (-74.988, 0.15, None),  # 10
        (77.079, 5.0, 1.60311),
        (-57.304, 1.8, 1.7552),
        (-405.975, d13, None),
        (-61.151, 1.8, 1.53996),
        (349.769, 0.15, None),  # 15
        (49.582, 4.0, 1.66755),
        (-181.288, 9.98, None),
        (-71.788, 1.5, 1.6398),
        (39.074, 7.0, None),
        (114.002, 4.0, 1.6968),  # 20
        (-47.524, d21, None),  # 21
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

"""Zoom lens, 19 elements, 36 to 342 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d25, d33
    1: (2.0, 33.8, 3.4, 25.5, 103.1723),
    2: (42.1, 17.5, 9.9, 12.1, 138.660379),
    3: (68.9, 1.1, 14.3, 3.1, 162.226061),
}


def rows(d5, d14, d22, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (194.48, 3.8, 1.72047),  # 1
        (78.92, 13.0, 1.497),
        (-283.05, 0.1, None),
        (70.17, 7.6, 1.497),
        (292.01, d5, None),  # 5
        (98.48, 2.0, 1.883),
        (27.88, 7.0, None),
        (-76.03, 3.0, 1.84666),
        (-55.86, 1.5, 1.883),
        (60.72, 1.2, None),  # 10
        (42.45, 6.7, 1.84666),
        (-42.45, 1.4, None),
        (-32.62, 1.5, 1.883),
        (229.43, d14, None),
        (0.0, 3.41, None),  # 15
        (110.64, 4.0, 1.697),
        (-163.7, 0.1, None),
        (57.75, 4.0, 1.66672),
        (309.28, 0.1, None),
        (615.63, 5.0, 1.6228),  # 20
        (-58.51, 2.3, 1.84666),
        (-1009.91, d22, None),
        (-184.04, 4.0, 1.84666),
        (-39.89, 1.5, 1.883),
        (82.83, d25, None),  # 25
        (-747.16, 9.0, 1.62374),
        (-29.42, 2.4, 1.883),
        (-70.61, 0.1, None),
        (451.12, 7.0, 1.53256),
        (-63.51, 0.1, None),  # 30
        (173.21, 2.0, 1.84666),
        (46.78, 8.0, 1.697),
        (-254.08, d33, None),  # 33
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

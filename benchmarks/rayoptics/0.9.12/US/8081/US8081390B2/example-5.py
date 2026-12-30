"""Zoom lens, 16 elements, 82.4 to 389.5 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d25, d28
    1: (5.09, 22.82, 10.06, 48.86, 28.19, 41.01925),
    2: (46.57, 12.7, 20.18, 36.81, 17.94, 63.299467),
    3: (66.27, 2.1, 30.78, 43.87, 3.65, 70.542886),
}


def rows(d5, d12, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (259.6002, 3.6, 1.79504),  # 1
        (117.843, 9.5, 1.49782),
        (-224.974, 0.2, None),
        (80.6825, 7.7, 1.49782),
        (295.3559, d5, None),  # 5
        (-435.975, 1.8, 1.83481),
        (71.8208, 4.0, None),
        (-106.7755, 1.7, 1.72916),
        (41.3365, 5.0, 1.7847),
        (-139.104, 5.2, None),  # 10
        (-56.8948, 2.0, 1.734),
        (1165.4359, d12, None),
        (97.2937, 5.5, 1.60311),
        (-93.6175, 0.2, None),
        (114.0679, 5.2, 1.49782),  # 15
        (-67.2334, 2.0, 1.80809),
        (-124.0377, 1.6, None),
        (0.0, d18, None),
        (-50.3282, 2.5, 1.48749),
        (-123.0151, d20, None),  # 20
        (184.2064, 2.9, 1.48749),
        (-99.1526, 0.2, None),
        (61.3376, 5.1, 1.48749),
        (-53.7718, 1.5, 1.80518),
        (-125.758, d25, None),  # 25
        (-89.6653, 4.0, 1.80518),
        (-27.5018, 1.4, 1.795),
        (89.8682, d28, None),  # 28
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

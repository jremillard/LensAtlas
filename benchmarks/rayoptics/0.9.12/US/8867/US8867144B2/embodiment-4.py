"""Zoom lens, 23 elements, 71.8 to 230 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d17, d22, d41
    1: (2.5167, 12.7284, 21.9412, 18.1051, 56.443814),
    2: (37.712, 20.0434, 15.5134, 10.5147, 56.363978),
    3: (60.9113, 35.5626, 1.5, 2.501, 56.390914),
}


def rows(d7, d10, d17, d22, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (168.9039, 2.0, 1.8061),  # 1
        (98.9727, 15.0, 1.437),
        (992.0413, 0.2, None),
        (150.4149, 7.0, 1.497),
        (288.2782, 0.2, None),  # 5
        (109.2986, 12.5, 1.497),
        (1870.7002, d7, None),
        (-776.2971, 4.3383, 1.90366),
        (-86.4752, 1.5, 1.6968),
        (70.74, d10, None),  # 10
        (170.2668, 1.3, 1.618),
        (55.4466, 8.0, None),
        (113.957, 1.3, 1.48749),
        (38.9641, 4.8, 1.80518),
        (99.8184, 4.057, None),  # 15
        (-59.8081, 1.3, 1.83481),
        (417.6836, d17, None),
        (452.6093, 3.8, 1.7725),
        (-84.597, 0.2, None),
        (57.1824, 7.4108, 1.48749),  # 20
        (-55.373, 1.3, 1.83481),
        (2673.0074, d22, None),
        (0.0, 1.5, None),
        (47.4953, 6.5818, 1.72916),
        (-218.9876, 1.5454, None),  # 25
        (42.0736, 4.6774, 1.497),
        (131.0314, 1.5022, None),
        (-215.3921, 1.5, 1.8061),
        (23.66, 8.0, 1.497),
        (-83.5476, 2.1511, None),  # 30
        (-93.1477, 3.7, 1.80518),
        (-32.7574, 1.0, 1.56883),
        (51.9678, 2.1285, None),
        (-139.1688, 1.0, 1.60342),
        (43.4693, 3.0, None),  # 35
        (85.1764, 4.95, 1.6968),
        (-45.5489, 2.8325, None),
        (-29.7059, 1.3, 1.90366),
        (-81.5868, 0.2, None),
        (200.1011, 3.8555, 1.84666),  # 40
        (-74.7257, d41, None),  # 41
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

"""Projection zoom lens, 17 elements, 57.41 to 42.12 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d20, d41
    1: (60.564, 24.971, 4.024, 93.997, 0.663),
    2: (66.382, 65.153, 2.88, 49.14, 0.204),
    3: (71.937, 104.584, 4.024, 3.01, 0.544),
}


def rows(d9, d14, d18, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, None),  # 1
        (180.162, 9.128, 1.5168),
        (1210.918, 1.25, None),
        (150.311, 8.42, 1.58913),
        (73.423, 12.757, None),  # 5
        (372.727, 4.993, 1.58913),
        (90.09, 14.635, None),
        (-169.593, 4.465, 1.497),
        (106.607, d9, None),
        (-1386.232, 4.671, 1.72342),  # 10
        (128.687, 2.336, None),
        (135.484, 16.692, 1.6968),
        (-122.708, 9.436, None),
        (0.0, d14, None),
        (-110.535, 5.831, 1.63854),  # 15
        (195.596, 3.296, None),
        (304.843, 9.182, 1.497),
        (-147.467, d18, None),
        (222.663, 10.544, 1.497),
        (-123.032, d20, None),  # 20
        (0.0, 4.772, None),
        (-184.866, 3.17, 1.497),
        (75.683, 2.068, None),
        (76.557, 6.595, 1.8061),
        (3722.731, 72.272, None),  # 25
        (-58.518, 3.891, 1.883),
        (179.78, 2.87, None),
        (293.346, 8.361, 1.497),
        (-81.593, 0.71, None),
        (177.656, 12.118, 1.497),  # 30
        (-74.876, 0.7, None),
        (206.852, 3.852, 1.7859),
        (78.076, 3.248, None),
        (91.808, 9.704, 1.497),
        (-343.98, 0.7, None),  # 35
        (134.131, 7.381, 1.497),
        (-412.318, 19.0, None),
        (0.0, 116.5, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 40
        (0.0, d41, None),  # 41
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

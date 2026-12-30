"""Zoom lens, 22 elements, 9.5 to 185.25 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.48  # no value depends on it

POSITIONS = {  # d7, d15, d18, d39
    1: (0.65, 53.75, 5.1, 10.00665),
    2: (35.6, 13.79, 10.11, 10.00856),
    3: (52.03, 6.32, 1.15, 10.04654),
}


def rows(d7, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (600.261, 2.2, 1.76168),  # 1
        (81.461, 11.42, 1.49845),
        (-290.956, 7.63, None),
        (86.701, 7.86, 1.62267),
        (3044.71, 0.15, None),  # 5
        (66.016, 6.01, 1.73234),
        (145.708, d7, None),
        (111.445, 0.8, 1.88814),
        (16.812, 4.65, None),
        (-47.842, 0.7, 1.82017),  # 10
        (33.779, 2.24, None),
        (28.944, 5.2, 1.81264),
        (-29.192, 0.54, None),
        (-24.664, 0.7, 1.79196),
        (132.572, d15, None),  # 15
        (-28.806, 0.75, 1.74679),
        (37.218, 3.81, 1.85501),
        (449.023, d18, None),
        (0.0, 1.8, None),
        (-231.233, 3.33, 1.6734),  # 20
        (-49.133, 0.2, None),
        (-170.365, 4.05, 1.51976),
        (-38.625, 0.2, None),
        (36.315, 10.16, 1.48915),
        (-35.564, 1.66, 1.83932),  # 25
        (0.0, 36.0, None),
        (97.385, 6.35, 1.50349),
        (-44.438, 0.2, None),
        (-535.654, 1.4, 1.83932),
        (21.016, 7.22, 1.50349),  # 30
        (-424.093, 1.5, None),
        (38.505, 8.29, 1.52033),
        (-27.482, 1.4, 1.77621),
        (91.36, 0.3, None),
        (38.429, 6.84, 1.5343),  # 35
        (-52.407, 5.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d39, None),  # 39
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

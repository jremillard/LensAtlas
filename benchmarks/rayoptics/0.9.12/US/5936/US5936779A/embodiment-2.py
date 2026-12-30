"""Camera lens, 12 elements, 45.06 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (64.2609, 4.764, 1.71615),  # 1
    (-125.1618, 0.15, None),
    (19.8663, 2.502, 1.48915),
    (13.5083, 5.441, None),
    (-29.2844, 2.0, 1.67158),  # 5
    (37.5423, 1.915, None),
    (-149.5157, 4.818, 1.48915),
    (38.7128, 0.15, None),
    (30.568, 3.5, 1.85504),
    (-84.1974, 1.694, None),  # 10
    (0.0, 3.791, None),
    (-35.5927, 7.268, 1.48915),
    (-14.0205, 2.0, 1.63004),
    (-25.879, 12.502, None),
    (-39.1822, 3.65, 1.80642),  # 15
    (65.3397, 7.151, 1.48915),
    (-29.9939, 8.891, None),
    (94.2482, 11.336, 1.48915),
    (-26.0615, 2.35, 1.54212),
    (-50.0229, 2.0, None),  # 20
    (81.4808, 4.179, 1.48915),
    (-659.6414, 1.8, None),
    (0.0, 2.0, 1.51825),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.51825),  # 25
    (0.0, 4.0, None),
    (0.0, 55.0, 1.58566),
    (0.0, 1.0, None),
    (0.0, 10.0, 1.51825),
    (0.0, 1.123961, None),  # 30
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

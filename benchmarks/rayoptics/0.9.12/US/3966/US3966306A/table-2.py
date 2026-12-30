"""Camera lens, 13 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (234.4, 6.5, 1.6031),  # 1
    (115.9, 48.9, None),
    (281.5, 14.1, 1.734),
    (121.9, 56.5, None),
    (600.7, 27.6, 1.62),  # 5
    (-416.3, 7.1, None),
    (205.1, 9.3, 1.7995),
    (129.4, 14.5, None),
    (280.4, 8.1, 1.5523),
    (111.9, 42.1, 1.72),  # 10
    (-101.4, 12.6, 1.5613),
    (-13184.4, 0.5, None),
    (102.0, 6.4, 1.72),
    (47.5, 16.9, None),
    (0.0, 4.3, 1.5168),  # 15
    (0.0, 0.0, None),
    (485.3, 11.7, 1.8051),
    (-264.1, 9.9, None),
    (-5686.1, 62.1, 1.4645),
    (-66.7, 0.5, None),  # 20
    (-273.7, 6.5, 1.8051),
    (151.0, 14.6, None),
    (-725.0, 23.4, 1.4645),
    (-100.0, 0.5, None),
    (-3616.9, 18.7, 1.6204),  # 25
    (-200.9, 200.0818, None),  # 26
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

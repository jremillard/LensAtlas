"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (386.19, 13.01, 1.6935),  # 1
    (1459.88, 0.4, None),
    (112.05, 7.91, 1.5182),
    (51.65, 25.77, None),
    (119.59, 6.83, 1.5168),  # 5
    (55.44, 18.44, None),
    (496.55, 48.7, 1.8052),
    (-673.5, 10.5, None),
    (380.44, 9.0, 1.8074),
    (784.82, 11.46, None),  # 10
    (206.07, 19.1, 1.7856),
    (-124.13, 1.0, None),
    (-185.94, 8.11, 1.8052),
    (130.51, 9.92, None),
    (-224.87, 8.6, 1.6968),  # 15
    (-110.37, 0.4, None),
    (-380.62, 4.5, 1.8052),
    (3855.2, 12.44, 1.7725),
    (-148.84, 0.4, None),
    (2078.92, 9.7, 1.6968),  # 20
    (-300.36, 151.228662, None),  # 21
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

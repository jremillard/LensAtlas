"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (290.19, 14.8, 1.6935),  # 1
    (841.69, 0.4, None),
    (100.56, 6.62, 1.5168),
    (45.81, 21.28, None),
    (126.62, 8.7, 1.5407),  # 5
    (60.06, 14.98, None),
    (991.75, 47.57, 1.8052),
    (-351.42, 10.72, None),
    (166.45, 9.0, 1.8052),
    (225.67, 10.95, None),  # 10
    (376.58, 18.23, 1.7885),
    (-110.0, 0.99, None),
    (-165.82, 7.38, 1.8052),
    (145.53, 7.6, None),
    (-370.93, 4.46, 1.8052),  # 15
    (-2975.77, 11.22, 1.6968),
    (-128.75, 0.4, None),
    (-272.25, 8.0, 1.6968),
    (-142.07, 0.4, None),
    (8405.48, 11.5, 1.6968),  # 20
    (-192.61, 151.784732, None),  # 21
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

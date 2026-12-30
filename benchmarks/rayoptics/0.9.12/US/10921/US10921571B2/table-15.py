"""Camera lens, 42 elements, 14.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.72  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 0.0, None),
    (24.8, 2.0, 1.883),
    (5.4, 2.1331, None),
    (-8.8, 14.84, 1.8042),  # 5
    (8.8, 0.02, 1.5673),
    (8.8, 7.88, 1.8467),
    (-27.4, 0.6, None),
    (14.02, 19.64, 1.5688),
    (-7.72, 0.02, 1.5673),  # 10
    (-7.72, 2.0, 1.8467),
    (-18.72, 0.3404, None),
    (38.4, 15.22, 1.8467),
    (8.0, 0.02, 1.5673),
    (8.0, 6.62, 1.497),  # 15
    (-52.0, 0.4213, None),
    (34.8, 5.72, 1.8467),
    (-43.5, 4.0008, None),
    (0.0, 0.0, None),
    (0.0, 4.0153, None),  # 20
    (37.66, 20.0, 1.9229),
    (-37.66, 0.4, None),
    (-51.2, 29.02, 1.9037),
    (11.752, 0.02, 1.5673),
    (11.752, 6.38, 1.8042),  # 25
    (-19.08, 1.5443, None),
    (-13.26, 2.04, 1.699),
    (11.752, 0.02, 1.5673),
    (11.752, 6.5, 1.744),
    (-21.6, 0.4, None),  # 30
    (0.0, 0.0, None),
    (0.0, 0.4, None),
    (21.6, 6.5, 1.744),
    (-11.752, 0.02, 1.5673),
    (-11.752, 2.04, 1.699),  # 35
    (13.26, 1.5443, None),
    (19.08, 6.38, 1.8042),
    (-11.752, 0.02, 1.5673),
    (-11.752, 29.02, 1.9037),
    (51.2, 0.4, None),  # 40
    (37.66, 20.0, 1.9229),
    (-37.66, 4.0153, None),
    (0.0, 0.0, None),
    (0.0, 4.0, None),
    (38.26, 5.38, 1.8061),  # 45
    (-261.4, 0.4, None),
    (9.18, 4.1, 1.9229),
    (7.0, 1.7817, None),
    (-33.67, 8.84, 1.8467),
    (8.0, 0.02, 1.5673),  # 50
    (8.0, 6.96, 1.8042),
    (-17.26, 13.2422, None),
    (-118.2, 6.5, 1.8052),
    (-7.06, 0.02, 1.5673),
    (-7.06, 2.04, 1.834),  # 55
    (-19.22, 0.6, None),
    (14.26, 8.72, 1.9229),
    (8.0, 2.6423, None),
    (-8.96, 4.0, 1.497),
    (-14.74, 0.6, None),  # 60
    (0.0, 0.5, 1.9108),
    (0.0, 2.0, None),
    (0.0, 0.0, None),
    (0.0, 2.0, None),
    (16.7862, 2.979, 1.883),  # 65
    (-573.7461, 3.1604, None),
    (-31.844, 1.0, 1.8052),
    (16.0133, 2.6152, None),
    (78.6384, 2.9264, 1.8042),
    (-23.1721, 3.5681, None),  # 70
    (-16.5, 3.0377, 1.8467),
    (-12.8019, 1.4321, None),
    (-12.2122, 1.0, 1.5673),
    (56.2537, 10.9906, None),
    (73.6545, 3.4246, 1.497),  # 75
    (-62.1419, 0.2, None),
    (34.1978, 3.6211, 1.497),
    (0.0, 11.0, None),
    (0.0, 4.2, 1.5168),
    (0.0, 1.0, None),  # 80
    (0.0, 0.049925, None),  # 81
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

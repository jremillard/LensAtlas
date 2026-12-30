"""Camera lens, 11 elements, 84.48 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (81.547, 8.428, 1.497),  # 1
    (-1130.66, 0.1, None),
    (56.023, 7.804, 1.497),
    (208.933, 0.1, None),
    (40.209, 8.425, 1.8042),  # 5
    (110.263, 1.18, None),
    (178.204, 2.5, 1.72825),
    (29.845, 8.856, None),
    (582.447, 3.226, 1.84666),
    (-135.665, 1.5, 1.744),  # 10
    (43.352, 19.544, None),
    (0.0, 3.403, None),
    (137.971, 1.5, 1.62004),
    (27.463, 6.645, 1.83481),
    (-116.833, 1.418, None),  # 15
    (-54.872, 4.333, 1.62588),
    (-175.705, 1.474, None),
    (99.865, 4.5, 1.834),
    (-61.446, 4.316, None),
    (-44.291, 2.654, 1.84666),  # 20
    (-847.695, 17.656, None),
    (0.0, 2.8, 1.5168),
    (0.0, 0.524, None),  # 23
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

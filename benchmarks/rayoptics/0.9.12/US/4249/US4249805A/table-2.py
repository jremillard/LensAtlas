"""Studio camera lens, wide angle, 12 elements, 18.491 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d14, d21
    1: (31.24962, 13.208),
    2: (30.76956, 13.68806),
}


def rows(d14, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (182.57774, 7.62, 1.613),  # 1
        (43.90136, 13.13688, None),
        (-1768.90172, 4.572, 1.613),
        (58.41492, 11.90752, None),
        (-125.63856, 4.572, 1.613),  # 5
        (104.24922, 7.23138, None),
        (122.72772, 4.572, 1.755),
        (51.43246, 32.48914, 1.702),
        (-82.36712, 0.635, None),
        (69.09054, 18.17624, 1.639),  # 10
        (-270.79956, 9.72058, None),
        (83.92414, 6.096, 1.678),
        (29.95168, 79.39786, None),
        (0.0, d14, None),
        (76.86548, 3.81, 1.755),  # 15
        (43.72356, 4.0894, None),
        (146.8755, 12.39012, 1.532),
        (-26.8478, 3.81, 1.755),
        (-51.15052, 0.635, None),
        (66.2305, 10.16, 1.518),  # 20
        (-61.9633, d21, None),
        (0.0, 65.9638, 1.517),
        (0.0, 0.0, None),  # 23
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
print(json.dumps(out))

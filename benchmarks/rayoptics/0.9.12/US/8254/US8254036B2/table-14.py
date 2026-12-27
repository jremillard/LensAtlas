"""US8254036B2/table-14: zoom lens, 30 elements, 32.946 to 1877.898 mm, f/7.04 to 17.55. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d8, d16, d23
    1: (32.946, 7.038, 40.725, 138.681, 2.529),
    2: (248.734, 7.019, 96.664, 63.073, 22.197),
    3: (1877.898, 17.545, 113.322, 4.964, 63.648),
}


def rows(d8, d16, d23):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (294.3607, 2.9, (1.51633, 64.14)),  # 1
        (97.8299, 18.532, (1.618, 63.33)),
        (-1069.1708, 0.12, None),
        (192.7874, 2.9, (1.834807, 42.71)),
        (77.4382, 16.911, (1.43875, 94.93)),  # 5
        (662.8557, 0.12, None),
        (81.0121, 13.454, (1.43875, 94.93)),
        (327.3442, d8, None),
        (225.4275, 1.2, (1.882997, 40.76)),
        (52.5241, 2.143, None),  # 10
        (148.6586, 1.2, (1.72342, 37.95)),
        (16.7483, 4.047, (1.92286, 18.9)),
        (35.1682, 7.008, None),
        (-44.9107, 2.058, (1.846609, 23.78)),
        (-25.7974, 1.2, (1.882997, 40.76)),  # 15
        (73.8616, d16, None),
        (73.8167, 5.252, (1.43875, 94.93)),
        (-69.2646, 0.12, None),
        (70.1794, 1.2, (1.903658, 31.32)),
        (35.2461, 6.269, (1.43875, 94.93)),  # 20
        (-152.5383, 0.12, None),
        (60.0153, 3.078, (1.696797, 55.53)),
        (222.4074, d23, None),
        (0.0, 0.6, None),  # 24: stop
        (0.0, 0.5, (1.516798, 64.2)),  # 25
        (0.0, 1.439, None),
        (117.5173, 1.2, (1.806098, 40.92)),
        (15.6108, 3.814, (1.6668, 33.05)),
        (149.9867, 1.26, None),
        (41.9588, 1.2, (1.581439, 40.75)),  # 30
        (25.73, 0.12, None),
        (13.5546, 3.421, (1.48749, 70.23)),
        (55.1078, 3.259, None),
        (-53.4304, 1.588, (1.834807, 42.71)),
        (28.9919, 2.738, None),  # 35
        (19.1928, 3.204, (1.496999, 81.54)),
        (-54.8105, 3.708, None),
        (49.6926, 3.395, (1.808372, 24.61)),
        (-13.6858, 2.668, (1.84666, 23.78)),
        (93.0784, 1.863, None),  # 40
        (-97.2381, 1.083, (1.882997, 40.76)),
        (5.7136, 2.887, (1.84666, 23.78)),
        (13.542, 2.926, None),
        (188.1151, 2.551, (1.698947, 30.13)),
        (-25.4125, 7.044, None),  # 45
        (23.8037, 4.104, (1.48749, 70.23)),
        (-11.5194, 1.2, (1.834807, 42.71)),
        (326.0944, 0.389, None),
        (29.2, 1.2, (1.785896, 44.2)),
        (17.2835, 11.147, None),  # 50
        (-69.3281, 1.2, (1.834807, 42.71)),
        (41.5446, 3.48, (1.43875, 94.93)),
        (-11.6179, 5.0, None),
        (0.0, 1.2, (1.516329, 64.1)),
        (0.0, 9.889, None),  # 55
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

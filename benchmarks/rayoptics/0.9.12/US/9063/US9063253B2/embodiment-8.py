"""US9063253B2/embodiment-8: zoom lens, 14 elements, 92.73 to 64.27 mm, f/2.88 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, object distance, d7, d13, d14, d16, d19, d27
    1: (92.73, 2.88, 1e10, 1.2001, 19.9758, 14.5889, 6.4281, 2.1476, 2.352),
    2: (81.26, 4.43, 214.241, 9.6636, 11.5123, 9.1257, 1.4208, 12.6181, 2.3642),
    3: (64.27, 5.77, 138.764, 19.0827, 2.0933, 1.7, 1.3855, 20.079, 2.2847),
}


def rows(d7, d13, d14, d16, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (165.2099, 5.45, (1.72, 50.23)),  # 1
        (-137.3248, 0.15, None),
        (63.1705, 7.45, (1.437, 95.1)),
        (-94.534, 1.2, (1.84666, 23.78)),
        (1050.8885, 0.15, None),  # 5
        (41.6835, 4.4, (1.437, 95.1)),
        (221.2241, d7, None),
        (162.625, 1.2, (1.816, 46.62)),
        (32.8151, 5.0267, None),
        (-46.0876, 1.0, (1.48749, 70.24)),  # 10
        (40.0762, 3.5037, None),
        (61.5513, 3.0, (1.84666, 23.78)),
        (-2237.7282, d13, None),
        (0.0, d14, None),  # 14: stop
        (317.4338, 3.2, (1.59282, 68.62)),  # 15
        (-80.716, d16, None),
        (105.292, 0.9, (1.72825, 28.46)),
        (29.5764, 6.5, (1.6779, 55.35)),
        (-95.3679, d19, None),
        (388.5153, 0.9, (1.58913, 61.13)),  # 20
        (22.7413, 2.7, (1.80518, 25.42)),
        (30.5439, 10.0791, None),
        (41.1691, 4.9, (1.72, 50.23)),
        (-190.284, 5.7513, None),
        (-79.9676, 1.2, (1.84666, 23.78)),  # 25
        (117.604, 43.4987, None),
        (0.0, d27, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

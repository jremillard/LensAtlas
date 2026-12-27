"""US9134512B2/embodiment-3: zoom lens, 21 elements, 18.67 to 299.5 mm, f/3.39 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24, d31, d38
    1: (18.67, 3.39, 0.16, 39.73, 2.15, 4.13, 1.06, 35.61),
    2: (54.99, 4.79, 28.2, 21.34, 4.22, 2.06, 0.93, 60.09),
    3: (299.5, 5.88, 64.25, 0.55, 5.19, 1.09, 0.86, 78.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.17915e-06, 8.18325e-09, -7.65482e-11, 1.27716e-13),
    16: (0.0, 1.18351e-05, -4.59099e-09, 6.07038e-11, 0.0),
    22: (0.0, 1.02052e-05, -5.73784e-08, 9.44671e-11, 1.15157e-12),
    25: (0.0, -3.76395e-05, 7.73456e-08, -2.24833e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24, d31, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (122.431, 0.99, (1.834, 37.2)),  # 1
        (60.793, 8.72, (1.497, 81.5)),
        (-392.652, 0.12, None),
        (58.524, 5.91, (1.497, 81.5)),
        (426.044, d5, None),  # 5
        (48.981, 1.2, (1.7725, 49.6)),
        (14.829, 7.8, None),
        (-37.698, 1.25, (1.816, 46.6)),
        (50.174, 0.15, None),
        (31.714, 4.34, (1.84666, 23.9)),  # 10
        (-57.423, 1.09, None),
        (-28.58, 1.01, (1.7725, 49.6)),
        (-220.269, d13, None),
        (0.0, 0.87, None),  # 14: stop
        (24.523, 2.73, (1.64769, 33.8)),  # 15
        (278.118, 2.24, None),
        (76.181, 1.99, (1.58144, 40.8)),
        (1771.317, 0.26, None),
        (52.02, 0.9, (1.80518, 25.4)),
        (17.446, 3.97, (1.51633, 64.1)),  # 20
        (205.969, d21, None),
        (-29.159, 2.16, (1.85026, 32.3)),
        (-16.343, 0.91, (1.6968, 55.5)),
        (89.053, d24, None),
        (88.343, 3.38, (1.48749, 70.2)),  # 25
        (-21.238, 0.0, None),
        (26.255, 4.68, (1.497, 81.5)),
        (-25.486, 1.11, (1.84666, 23.9)),
        (354.962, 0.2, None),
        (78.659, 2.9, (1.801, 35)),  # 30
        (-42.56, d31, None),
        (154.242, 1.2, (1.883, 40.8)),
        (16.96, 3.0, None),
        (-72.975, 2.43, (1.80518, 25.4)),
        (-25.285, 1.2, (1.883, 40.8)),  # 35
        (219.033, 0.15, None),
        (29.491, 3.4, (1.69895, 30.1)),
        (-222.141, d38, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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

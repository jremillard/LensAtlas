"""US11899191B2/example-7: zoom lens, 26 elements, 28 to 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d16, d25, d28, d34
    1: (28.0, 2.5, 1.17, 30.74, 11.29, 14.33),
    2: (80.0, 2.5, 44.67, 1.0, 7.11, 4.76),
    3: (100.0, 2.5, 50.94, 4.1, 0.99, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.53004e-07, 5.9897e-11, -1.25485e-14),
    17: (0.0, 2.24213e-06, -3.64547e-10, 1.83794e-12),
    30: (0.0, -1.61666e-06, 3.08898e-11, -5.53302e-13),
}  # fmt: skip


def rows(d16, d25, d28, d34):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (183.235, 2.5, (1.8485, 43.8)),  # 1
        (52.323, 25.17, None),
        (-152.609, 2.5, (1.6956, 59)),
        (1412.556, 0.12, None),
        (95.149, 6.81, (1.85896, 22.7)),  # 5
        (361.124, 18.05, None),
        (-186.582, 2.4, (1.6134, 44.3)),
        (745.577, 3.56, (1.84666, 23.8)),
        (2468.566, 1.0, None),
        (168.444, 7.45, (1.60311, 60.6)),  # 10
        (-211.336, 0.3, None),
        (136.224, 2.5, (1.84666, 23.8)),
        (62.581, 18.91, (1.43875, 94.9)),
        (-94.739, 0.2, None),
        (76.622, 6.91, (1.703, 52.4)),  # 15
        (324.409, d16, None),
        (105.978, 2.0, (1.90366, 31.3)),
        (27.249, 7.91, None),
        (-49.274, 1.01, (1.5941, 60.5)),
        (37.479, 7.0, (1.95375, 32.3)),  # 20
        (-121.845, 0.34, None),
        (-223.695, 1.78, (1.85025, 30.1)),
        (-100.81, 3.56, None),
        (-33.771, 1.0, (1.6956, 59)),
        (-76.287, d25, None),  # 25
        (-78.222, 1.0, (1.95375, 32.3)),
        (99.123, 3.57, (1.89286, 20.4)),
        (-294.46, d28, None),
        (0.0, 1.0, None),  # 29: stop
        (76.964, 3.59, (1.95375, 32.3)),  # 30
        (4726.149, 0.12, None),
        (43.651, 4.99, (1.55032, 75.5)),
        (175.192, 1.0, (1.883, 40.7)),
        (71.494, d34, None),
        (47.401, 5.97, (1.48749, 70.2)),  # 35
        (-443.615, 0.12, None),
        (41.689, 9.92, (1.43875, 94.7)),
        (-184.574, 0.5, None),
        (41.343, 1.0, (1.95375, 32.3)),
        (17.821, 11.26, (1.53172, 48.8)),  # 40
        (189.712, 1.89, None),
        (-73.21, 4.06, (1.59522, 67.7)),
        (-20.366, 1.0, (1.963, 24.1)),
        (51.282, 7.91, None),
        (154.702, 5.25, (1.89286, 20.4)),  # 45
        (-48.599, 48.92, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

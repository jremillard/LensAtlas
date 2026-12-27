"""US11899191B2/example-1: zoom lens, 26 elements, 31.2 to 89.85 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d14, d21, d24, d30
    1: (31.2, 1.51, 1.0, 26.79, 10.1, 32.01),
    2: (70.0, 1.51, 45.16, 4.4, 6.21, 14.13),
    3: (89.85, 1.51, 55.23, 4.92, 1.5, 8.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, -1.1387e-06, 8.24584e-11, -1.78933e-13),
}  # fmt: skip


def rows(d14, d21, d24, d30):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (693.573, 6.56, (1.6727, 32.1)),  # 1
        (-297.435, 0.2, None),
        (1163.126, 3.0, (1.883, 40.8)),
        (130.288, 27.54, None),
        (-107.539, 2.4, (1.883, 40.8)),  # 5
        (394.981, 2.81, (1.85478, 24.8)),
        (11811.791, 2.37, None),
        (-1910.285, 7.79, (1.6779, 55.3)),
        (-98.96, 0.3, None),
        (216.229, 2.5, (1.84666, 23.8)),  # 10
        (96.083, 10.84, (1.59522, 67.7)),
        (-262.024, 0.2, None),
        (78.107, 7.7, (1.76385, 48.5)),
        (277.456, d14, None),
        (193.297, 1.5, (1.76385, 48.5)),  # 15
        (50.331, 3.88, None),
        (424.966, 1.5, (1.53775, 74.7)),
        (40.836, 6.85, (1.85478, 24.8)),
        (136.366, 3.39, None),
        (-95.874, 1.5, (1.883, 40.8)),  # 20
        (365.144, d21, None),
        (-68.978, 4.43, (1.89286, 20.4)),
        (-34.985, 1.5, (1.801, 35)),
        (274.566, d24, None),
        (0.0, 1.35, None),  # 25: stop
        (272.94, 6.72, (1.76385, 48.5)),
        (-104.186, 0.2, None),
        (63.581, 11.23, (1.816, 46.6)),
        (-86.726, 1.5, (1.7888, 28.4)),
        (106.947, d30, None),  # 30
        (-1058.507, 1.5, (1.89286, 20.4)),
        (51.139, 8.29, (1.43875, 94.9)),
        (-191.534, 0.2, None),
        (188.08, 6.25, (1.90525, 35)),
        (-180.464, 0.2, None),  # 35
        (54.179, 12.8, (1.89286, 20.4)),
        (-68.79, 1.3, (1.79952, 42.2)),
        (-2577.667, 2.58, None),
        (833.119, 1.3, (1.85478, 24.8)),
        (23.0, 8.76, (1.816, 46.6)),  # 40
        (37.205, 2.5, None),
        (65.563, 8.59, (1.816, 46.6)),
        (-43.421, 1.3, (1.85478, 24.8)),
        (-246.393, 39.0, None),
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

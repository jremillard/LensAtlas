"""US12007540B2/example-5: zoom lens, 17 elements, 72.089 to 291.216 mm, f/4.11 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d27
    1: (72.089, 4.11, 1.999, 16.215, 14.635, 2.46, 2.587),
    2: (127.828, 5.08, 19.042, 4.357, 8.753, 8.342, 13.994),
    3: (291.216, 5.76, 67.176, 1.434, 15.415, 1.68, 33.312),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -3.8101959e-06, -7.4330052e-07, 4.7764585e-08, 8.2871442e-09, -7.127612e-10, -2.2376391e-11, 2.6543103e-12),
    15: (0.0, 1.2057187e-05, -6.1289249e-07, 9.5544449e-09, 1.2023483e-08, -7.8739197e-10, -3.7131956e-11, 3.4558207e-12),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (162.71535, 2.0, (1.72047, 34.71)),  # 1
        (80.30418, 5.525, (1.52841, 76.45)),
        (1732.34393, 0.15, None),
        (105.6071, 4.367, (1.52841, 76.45)),
        (1833.98806, d5, None),  # 5
        (50.96451, 1.0, (1.63854, 55.38)),
        (31.27733, 5.703, (1.54072, 47.23)),
        (-116.40591, 3.513, None),
        (-334.05327, 1.01, (1.72916, 54.68)),
        (14.6954, 4.019, (1.85025, 30.05)),  # 10
        (27.0835, 4.02, None),
        (-30.2865, 1.0, (1.883, 40.76)),
        (242.48499, d13, None),
        (24.28616, 6.0, (1.4971, 81.56)),
        (-71.6563, 0.15, None),  # 15
        (44.41795, 1.0, (1.83481, 42.74)),
        (16.64892, 6.828, (1.497, 81.54)),
        (-60.14473, 2.55, None),
        (0.0, d19, None),  # 19: stop
        (27.55884, 1.0, (1.85025, 30.05)),  # 20
        (15.0296, 5.101, (1.744, 44.79)),
        (-729.00902, d22, None),
        (36.86908, 1.0, (1.83481, 42.74)),
        (13.35164, 1.811, None),
        (-97.63465, 1.0, (1.497, 81.54)),  # 25
        (10.77446, 3.188, (1.56732, 42.82)),
        (67.61985, d27, None),
        (-53.76551, 2.515, (1.6398, 34.47)),
        (-30.39235, 34.157, None),
        (0.0, 2.85, (1.54763, 54.99)),  # 30
        (0.0, 1.073, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

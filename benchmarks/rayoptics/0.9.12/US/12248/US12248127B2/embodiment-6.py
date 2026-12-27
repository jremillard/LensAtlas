"""US12248127B2/embodiment-6: zoom lens, 13 elements, 24.719 to 43.65 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d9, d15, d17, d23
    1: (24.719, 2.91, 23.476, 10.685, 2.206, 6.022, 1.0),
    2: (33.901, 2.91, 11.524, 5.546, 2.063, 6.164, 9.013),
    3: (43.65, 2.91, 4.479, 1.845, 2.156, 6.072, 16.557),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -3.95079e-06, -2.56387e-08, -2.83126e-10, -6.21002e-14, -2.18663e-15),
    12: (0.0, 1.5775e-05, -1.78106e-08, -1.54441e-10, -9.95994e-13, 9.02354e-16),
    22: (0.0, -8.68425e-05, 2.00621e-08, 2.83431e-10, -7.0624e-12, 6.08187e-14),
    23: (0.0, -7.10563e-05, 1.10831e-07, -3.10811e-10, 1.52486e-12, 6.68018e-15),
}  # fmt: skip


def rows(d6, d9, d15, d17, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.558, 1.6, (1.6968, 55.46)),  # 1
        (23.562, 8.7, None),
        (-824.263, 1.2, (1.497, 81.61)),
        (31.222, 5.3, None),
        (29.335, 3.0, (1.84666, 23.78)),  # 5
        (40.544, d6, None),
        (30.587, 1.0, (1.83481, 42.72)),
        (17.282, 5.5, (1.61997, 63.88)),
        (180.487, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (36.477, 2.55, (1.59349, 67)),
        (188.34, 0.26, None),
        (33.044, 1.0, (1.60342, 38.03)),
        (17.124, 8.1, (1.497, 81.61)),
        (-32.265, d15, None),  # 15
        (189.357, 0.8, (1.56883, 56.04)),
        (16.386, d17, None),
        (40.517, 6.7, (1.755, 52.32)),
        (-21.706, 0.28, None),
        (-24.479, 1.0, (1.54072, 47.23)),  # 20
        (25.518, 4.9, None),
        (-73.79, 1.8, (1.80604, 40.74)),
        (-219.998, d23, None),
        (26891.8, 3.2, (1.72916, 54.67)),
        (-92.223, 12.5, None),  # 25
        (0.0, 2.5, (1.5168, 64.17)),
        (0.0, 1.0, None),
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

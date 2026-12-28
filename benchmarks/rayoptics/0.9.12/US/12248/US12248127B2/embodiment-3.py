"""US12248127B2/embodiment-3: zoom lens, 12 elements, 24.722 to 43.649 mm, f/2.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d16, d18, d24
    1: (24.722, 2.91, 31.322, 2.907, 6.044, 13.0),
    2: (33.903, 2.91, 13.54, 2.64, 6.312, 19.158),
    3: (43.649, 2.91, 2.429, 2.6, 6.352, 25.322),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.42337e-06, -4.13743e-09, -1.0093e-11, 6.08312e-14, -1.34618e-16),
    8: (0.0, -7.53617e-06, 2.23917e-08, 2.23406e-11, 1.62568e-12, -5.76875e-15),
    9: (0.0, 1.48132e-05, 3.88226e-08, 1.2126e-10, 1.24904e-12, -4.43535e-15),
    23: (0.0, -9.92712e-05, 1.9662e-07, 3.1224e-10, -7.57955e-12, 3.296e-14),
    24: (0.0, -7.60952e-05, 3.13986e-07, -6.31332e-10, 4.37504e-14, 4.95619e-15),
}  # fmt: skip


def rows(d6, d16, d18, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.952, 1.5, (1.72916, 54.67)),  # 1
        (21.265, 10.9, None),
        (237.042, 1.2, (1.497, 81.61)),
        (37.966, 6.4, None),
        (47.328, 3.1, (1.8, 29.84)),  # 5
        (97.297, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (47.289, 4.4, (1.61875, 63.73)),
        (-50.951, 1.45, None),
        (-29.943, 1.0, (1.51823, 58.9)),  # 10
        (-309.633, 0.26, None),
        (91.408, 5.4, (1.497, 81.61)),
        (-29.493, 0.2, None),
        (131.839, 1.0, (1.65412, 39.68)),
        (19.682, 8.4, (1.497, 81.61)),  # 15
        (-29.677, d16, None),
        (181.727, 0.8, (1.5168, 64.2)),
        (17.55, d18, None),
        (30.729, 7.8, (1.59282, 68.62)),
        (-23.631, 0.2, None),  # 20
        (-38.214, 1.0, (1.5168, 64.2)),
        (34.923, 5.26, None),
        (-45.12, 1.8, (1.76802, 49.24)),
        (-339.37, d24, None),
        (0.0, 2.5, (1.5168, 64.17)),  # 25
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

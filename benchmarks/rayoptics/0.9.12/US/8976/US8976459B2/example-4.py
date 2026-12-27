"""US8976459B2/example-4: zoom lens, 13 elements, 4.4 to 21.12 mm, f/1.31 to 2.14. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d22, d24
    1: (4.4, 1.31, 0.3, 20.0, 1.52, 5.93),
    2: (9.64, 1.74, 4.97, 5.8, 5.06, 8.14),
    3: (21.12, 2.14, 15.73, 1.45, 11.9, 7.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -9.16653e-05, -8.86231e-07, 6.04505e-08, -2.40563e-09),
    7: (0.0, -2.28373e-04, 1.05144e-06, -4.52591e-08, -7.44012e-10),
    11: (0.0, -9.21278e-05, 1.59146e-07, -2.07857e-08, 3.49112e-10),
    12: (0.0, 1.21111e-04, -3.99859e-07, 1.39955e-08, 0.0),
    22: (0.0, -5.72085e-05, -1.30176e-07, -1.55534e-08, 0.0),
    23: (0.0, -4.70865e-05, -2.90721e-08, 1.22122e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.157, 0.6, (1.94595, 17.98)),  # 1
        (20.0, 3.52, (1.7725, 49.6)),
        (115.717, d3, None),
        (78.736, 0.4, (1.883, 40.76)),
        (7.004, 4.15, None),  # 5
        (-26.093, 0.4, (1.7432, 49.34)),
        (41.118, 1.61, None),
        (44.604, 1.37, (1.94595, 17.98)),
        (-62.307, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (9.227, 2.6, (1.85135, 40.1)),
        (961.126, 0.1, None),
        (18.17, 0.4, (1.76182, 26.52)),
        (17.828, 0.1, None),
        (10.323, 0.75, (1.883, 40.76)),  # 15
        (9.568, 0.4, (1.8081, 22.76)),
        (6.286, 2.45, None),
        (-25.701, 0.4, (1.78472, 25.68)),
        (9.205, 2.18, (1.59201, 67.02)),
        (-21.267, 0.1, None),  # 20
        (-481.785, 1.47, (1.7432, 49.34)),
        (-16.676, d22, None),
        (11.79, 2.2, (1.497, 81.54)),
        (70.0, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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

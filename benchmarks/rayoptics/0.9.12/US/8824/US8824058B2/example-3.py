"""US8824058B2/example-3: zoom lens, 8 elements, 3.19 to 7.98 mm, f/1.84 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d9, d17
    1: (3.19, 1.84, 12.05, 7.1, 0.0),
    2: (7.98, 3.1, 3.55, 0.95, 6.16),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, -3.92896399e-04, 1.59073904e-03, -5.69315036e-05, -3.09012532e-05, 3.08376455e-06, 2.01913214e-07, -3.35542117e-08, 7.17802063e-10, 4.82375497e-10, -6.07407734e-11, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -2.13763767e-03, 2.91750862e-03, -3.58929668e-04, -2.16238082e-05, 3.52532145e-06, 5.8503576e-07, 1.83747727e-08, -1.27915817e-08, -1.5032164e-09, 2.23818828e-10, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.76132207e-03, -1.20250122e-03, 6.05031687e-04, -8.55614525e-05, -4.99565629e-06, 6.90298187e-07, 1.79779961e-07, 4.74445204e-09, -4.60842095e-10, -2.98218247e-10, 3.48935761e-11, -1.45031348e-11, -3.10067265e-12, 3.84662428e-13),
    11: (0.0, 1.62917632e-03, -2.5432699e-04, 3.97279047e-04, -2.21530506e-05, -9.51075191e-06, 1.17877317e-06, -6.41427571e-08, 6.39564855e-09, 3.66096527e-09, 5.76689611e-11, -1.74705742e-10, 3.01805056e-11, -4.18867888e-13, -7.01204898e-13),
}  # fmt: skip


def rows(d8, d9, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.0197, 0.8, (1.7859, 44.2)),  # 1
        (8.8085, 3.13, None),
        (-29.3048, 2.54, (1.53389, 56)),
        (-15.3177, 0.26, None),
        (-387.3951, 0.7, (1.7859, 44.2)),  # 5
        (5.9157, 2.44, None),
        (7.9344, 1.56, (1.92286, 18.9)),
        (11.3636, d8, None),
        (0.0, d9, None),  # 9: stop
        (11.4802, 1.5, (1.53389, 56)),  # 10
        (59.6824, 0.1, None),
        (9.5074, 4.2, (1.497, 81.5)),
        (-11.0673, 0.92, None),
        (14.9169, 0.74, (1.92286, 20.9)),
        (6.0354, 0.95, None),  # 15
        (17.4298, 2.23, (1.51742, 52.4)),
        (-14.7168, d17, None),
        (0.0, 1.01, (1.51633, 64.1)),
        (0.0, 6.79, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

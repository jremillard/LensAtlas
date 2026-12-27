"""US8824058B2/example-5: zoom lens, 8 elements, 3.18 to 7.95 mm, f/1.84 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d9, d17
    1: (3.18, 1.84, 11.88, 7.11, 0.0),
    2: (7.95, 3.1, 3.55, 0.96, 6.15),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 1.15512555e-03, 4.63209518e-04, 1.00473917e-04, -2.62873609e-05, 1.35555017e-06, 5.74392491e-09, -2.60745641e-08, 5.11033586e-09, 8.6435518e-10, -1.4407998e-10, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.94623465e-03, 2.52796589e-03, -3.74279507e-04, -1.43978882e-05, 4.10668149e-06, 5.42252724e-07, 4.15486735e-09, -1.45090144e-08, -1.53424052e-09, 2.60125627e-10, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.92172358e-03, -1.18082835e-03, 5.95776768e-04, -8.55219828e-05, -4.7207841e-06, 7.37744871e-07, 1.82849964e-07, 5.54926203e-09, -3.93487769e-10, -2.92839034e-10, 3.11584436e-11, -1.47954864e-11, -2.87211663e-12, 3.00829759e-13),
    11: (0.0, 1.98334763e-03, -3.45009857e-04, 4.03232975e-04, -2.20337853e-05, -9.21699036e-06, 1.20539081e-06, -6.65042934e-08, 5.97488617e-09, 3.8200197e-09, 9.08656714e-11, -1.56124185e-10, 2.62156555e-11, 1.04054388e-12, -1.03639592e-12),
}  # fmt: skip


def rows(d8, d9, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.942, 0.8, (1.7859, 44.2)),  # 1
        (8.7868, 2.94, None),
        (-70.8941, 2.93, (1.53389, 56)),
        (-26.6446, 0.37, None),
        (400.8261, 0.7, (1.7859, 44.2)),  # 5
        (5.8867, 2.44, None),
        (8.1404, 1.54, (1.92286, 18.9)),
        (11.852, d8, None),
        (0.0, d9, None),  # 9: stop
        (11.2098, 1.5, (1.53389, 56)),  # 10
        (52.9915, 0.1, None),
        (9.2969, 4.14, (1.497, 81.5)),
        (-11.5666, 0.87, None),
        (14.2844, 0.7, (1.92286, 20.9)),
        (5.9671, 0.95, None),  # 15
        (15.0986, 2.25, (1.51742, 52.4)),
        (-16.6844, d17, None),
        (0.0, 1.01, (1.51633, 64.1)),
        (0.0, 6.81, None),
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

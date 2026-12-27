"""US8094382B2/table-33: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 14.89, 3.0, 2.977, 0.588325),
    2: (9.62, 3.7, 5.867, 8.107, 2.563, 0.587405),
    3: (19.42, 5.9, 0.995, 17.929, 1.55, 0.580789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.896e-04, 2.251e-05, -3.171e-07, -1.611e-09),
    4: (0.0, -9.238e-04, 2.759e-05, -4.95e-07, 0.0),
    10: (0.0, -3.01e-03, -3.94e-04, -6.527e-05, 2.043e-08),
    11: (0.0, 1.504e-03, -9.286e-05, -1.479e-04, 1.371e-05),
    12: (0.0, 5.87e-04, -2.874e-05, 6.167e-07, 0.0),
    13: (0.0, 1.085e-03, -4.917e-05, 9.812e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.044, 0.7, (1.72, 50.3)),  # 1: stop
        (7.065, 2.571, None),
        (27.38, 1.0, (1.54358, 55.7)),
        (12.456, 0.2, None),
        (9.467, 1.5, (1.94594, 18)),  # 5
        (12.991, d6, None),
        (4.719, 1.8, (1.883, 40.8)),
        (-7.863, 0.6, (1.76182, 26.6)),
        (4.741, 0.55, None),
        (4.014, 1.1, (1.54358, 55.7)),  # 10
        (4.308, d11, None),
        (43.104, 1.8, (1.54358, 55.7)),
        (-11.461, d13, None),
        (0.0, 0.35, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 55.7)),
        (0.0, d17, None),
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

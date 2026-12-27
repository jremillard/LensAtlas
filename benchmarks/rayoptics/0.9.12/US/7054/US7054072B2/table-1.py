"""US7054072B2/table-1: zoom lens, 6 elements, 5 to 13.5 mm, f/3.22 to 5.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d11
    1: (5.0, 3.22, 9.18, 6.578),
    2: (8.24, 4.04, 3.9, 9.104),
    3: (13.5, 5.39, 0.725, 13.255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.4886, 7.311e-03, -4.7308e-04, 3.2015e-05, -1.0426e-06),
    5: (-1.096, 0.0, 2.5755e-04, -7.7718e-05, -1.0822e-07),
    6: (-13.769, -7.7187e-04, 3.4108e-04, -1.4188e-04, 7.4981e-06),
    11: (8.00044, 2.0569e-03, 3.8219e-04, -6.9746e-05, 2.8466e-05),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.8657, 1.0, (1.80025, 40.8)),  # 1: stop
        (3.6748, 1.557, None),
        (6.6658, 1.268, (1.84666, 23.785)),
        (15.1935, d4, None),
        (4.0754, 1.264, (1.56907, 71.315)),  # 5
        (-34.1334, 0.212, None),
        (4.1351, 0.967, (1.62041, 60.344)),
        (9.9538, 0.4, (2.08165, 30.288)),
        (3.1948, 0.585, None),
        (66.3961, 0.904, (1.67407, 55)),  # 10
        (-11.3711, d11, None),
        (0.0, 0.38, (1.54892, 69.759)),
        (0.0, 0.7, None),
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
print(json.dumps(out))

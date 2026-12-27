"""US9128275B2/table-7: zoom lens, 9 elements, 5.9 to 17.23 mm, f/1.45 to 2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d18
    1: (5.9, 1.45, 20.83, 8.49, 1.0),
    2: (11.8, 1.93, 4.63, 4.33, 5.16),
    3: (17.23, 2.38, 2.04, 0.49, 9.0),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    10: (-0.087097, 1.56144e-04, -3.67771e-04, 2.1425e-04, -1.07333e-04, 1.85016e-05, 2.90973e-06, -2.19005e-06, 5.64027e-07, -7.3832e-08, -1.62383e-09, 1.71301e-09, -8.1902e-11, -1.944e-11, 1.68521e-12),
    11: (3.52718, 9.3156e-05, 1.27067e-04, 1.91394e-05, 2.96199e-05, -3.21698e-05, 7.68809e-06, 7.36796e-07, -4.50673e-07, 1.23594e-08, 6.97425e-09, 6.01222e-10, -2.25832e-10, 2.34146e-12, 1.16898e-12),
}  # fmt: skip


def rows(d8, d9, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.6409, 7.04, (1.6968, 55.53)),  # 1
        (212.762, 1.19, None),
        (519.1309, 2.0, (1.51633, 64.14)),
        (8.2533, 5.52, None),
        (-25.7871, 0.8, (1.72, 50.23)),  # 5
        (17.7553, 0.5, None),
        (16.3399, 3.46, (1.90366, 31.32)),
        (69.9385, d8, None),
        (0.0, d9, None),  # 9: stop
        (9.4874, 4.79, (1.58913, 61.14)),  # 10
        (-19.8761, 0.32, None),
        (85.857, 1.06, (1.738, 32.26)),
        (7.7097, 4.9, (1.497, 81.54)),
        (-19.113, 0.5, None),
        (-52.4482, 0.8, (1.72047, 34.71)),  # 15
        (7.1234, 0.54, None),
        (8.5809, 2.98, (1.85026, 32.27)),
        (-91.8921, d18, None),
        (0.0, 1.5, (1.51633, 64.14)),
        (0.0, 5.87, None),  # 20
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))

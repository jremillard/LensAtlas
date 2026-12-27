"""US8767312B2/example-4: zoom lens, 11 elements, 5.169 to 49.611 mm, f/3.91 to 6.26. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d11, d17, d19
    1: (5.169, 3.91, 0.243, 12.519, 4.742, 1.568),
    2: (16.8, 5.612, 5.168, 4.12, 4.45, 8.002),
    3: (49.611, 6.262, 11.494, 0.696, 12.114, 1.665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.87586e-06, -5.39937e-07, 0.0, 0.0),
    4: (-1.0, 3.00789e-05, -1.93704e-08, -2.09144e-10, 0.0),
    7: (0.0, -2.1742e-04, -8.46972e-06, 5.72783e-09, 0.0),
    9: (0.0, -4.1607e-04, -4.08445e-05, 0.0, 0.0),
    10: (0.0, -6.81102e-04, -4.38347e-05, 0.0, 0.0),
    13: (-0.178, 8.10235e-04, 1.4707e-04, 6.97154e-06, 2.84551e-06),
    14: (-3.249, 1.68031e-03, 1.1633e-04, 3.00974e-05, 5.06249e-07),
    15: (-0.163, 3.91452e-04, -1.93288e-04, 7.80962e-05, -1.12898e-05),
    18: (0.0, -5.13572e-04, 1.23209e-05, -2.56619e-07, 0.0),
    19: (0.0, -5.4248e-04, 3.3489e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (12.9837, 0.63, (1.94595, 17.98)),  # 1
        (10.3471, 0.15, (1.63494, 23.22)),
        (10.7059, 2.4395, (1.61881, 63.85)),
        (-171.0581, d4, None),
        (329136.3206, 0.45, (2.0033, 28.27)),  # 5
        (6.1657, 1.4211, None),
        (-42.8104, 0.4804, (1.63494, 23.22)),
        (-10.8625, 0.5, (1.77377, 47.18)),
        (7.676, 0.2, None),
        (6.1392, 1.3, (1.6298, 19.2)),  # 10
        (324.1097, d11, None),
        (0.0, -0.2, None),  # 12: stop
        (5.5846, 1.4, (1.58313, 59.38)),
        (-14.0167, 0.0446, None),
        (3.7068, 2.3942, (1.51633, 64.14)),  # 15
        (279.7276, 0.3523, (2.0033, 28.27)),
        (2.9742, d17, None),
        (8.759, 1.9227, (1.58313, 59.38)),
        (46280.0, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.497, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))

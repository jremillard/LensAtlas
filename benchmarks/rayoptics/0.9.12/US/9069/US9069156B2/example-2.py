"""US9069156B2/example-2: zoom lens, 13 elements, 4.3 to 208 mm, f/2.87 to 7.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d12, d21, d24
    1: (4.3, 2.87, 0.78, 34.26, 10.24, 7.62, 9.57),
    2: (13.3, 5.0, 17.7, 13.22, 3.39, 9.38, 18.6),
    3: (208.0, 7.07, 63.2, 0.9, -0.5, 33.52, 9.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-17518.7, 1.82087e-05, 2.83972e-07, -7.97912e-09, 4.09945e-11, 2.2122e-14),
    7: (0.120528, -7.55082e-05, 1.39022e-06, -4.15841e-09, -7.59217e-10, -2.97367e-12),
    13: (-0.158517, -2.35006e-05, -4.60642e-07, 3.315e-09, 2.62605e-10, 0.0),
    14: (90.3683, 1.28628e-04, 2.76898e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (118.898, 1.0, (1.834, 37.2)),  # 1
        (51.355, 5.65, (1.43875, 94.9)),
        (-146.583, 0.18, None),
        (44.384, 3.6, (1.59282, 68.6)),
        (180.112, d5, None),  # 5
        (330.723, 0.7, (1.883, 40.8)),
        (8.391, 4.69, None),
        (-36.639, 0.5, (1.804, 46.6)),
        (29.17, 0.2, None),
        (16.884, 2.0, (1.94595, 18)),  # 10
        (84.719, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.061, 3.05, (1.55332, 71.7)),
        (-71.895, 2.21, None),
        (26.902, 0.5, (1.64769, 33.8)),  # 15
        (12.571, 0.36, None),
        (21.417, 0.5, (1.804, 46.6)),
        (8.405, 2.5, (1.456, 90.3)),
        (-25.249, 0.3, None),
        (-273.798, 0.5, (1.43875, 94.9)),  # 20
        (46.826, d21, None),
        (24.63, 2.5, (1.7495, 35.3)),
        (-27.309, 0.5, (1.94595, 18)),
        (-144.5, d24, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 25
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))

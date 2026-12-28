"""US8964304B2/example-2: zoom lens, 7 elements, 4.87 to 48.5 mm, f/3.55 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (4.87, 3.55, 1.33, 20.02, 6.14, 3.22),
    2: (7.34, 3.87, 3.01, 11.9, 5.47, 5.64),
    3: (22.2, 5.02, 16.23, 3.32, 7.32, 9.71),
    4: (48.5, 5.79, 25.34, 0.95, 14.98, 5.78),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, 6.26238e-08, 0.0, -1.22122e-08, 0.0, 1.7906e-10, 0.0, 0.0),
    5: (-0.501501, -2.42927e-04, 1.35924e-04, -1.15312e-04, 1.4913e-05, 0.0, 1.00441e-07, 0.0, -2.64612e-08, 0.0, 4.87087e-10),
    8: (-0.814626, 0.0, -3.88658e-04, 0.0, -2.01115e-05, 0.0, 2.06505e-06, 0.0, -1.2285e-06, 0.0, 0.0),
    9: (0.0, 0.0, -7.58286e-05, 0.0, 1.5686e-05, 0.0, -1.2084e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-5.86588, -2.02877e-04, -2.92829e-05, 0.0, 5.70356e-07, 0.0, -5.02333e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, -3.17846e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.563, 3.31, (1.7725, 49.6)),  # 1
        (-46.732, 0.7, (2.00069, 25.5)),
        (-693.658, d3, None),
        (-47.006, 1.2, (1.85135, 40.1)),
        (5.122, 1.7, None),  # 5
        (8.701, 1.87, (2.14352, 17.8)),
        (14.029, d7, None),
        (5.53, 1.89, (1.58313, 59.4)),
        (-16.775, 0.85, None),
        (6.26, 0.85, (2.10205, 16.8)),  # 10
        (3.998, 0.6, None),
        (0.0, d12, None),  # 12: stop
        (14.9, 1.4, (1.6935, 53.2)),
        (-451.928, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
        (0.0, 0.51, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
print(json.dumps(out))

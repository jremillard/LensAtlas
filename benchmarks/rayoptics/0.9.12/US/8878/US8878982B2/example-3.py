"""US8878982B2/example-3: zoom lens, 13 elements, 4.61 to 45.93 mm, f/1.44 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d12, d21, d24
    1: (4.61, 1.44, 0.8, 11.0, 12.39, 5.37, 1.5),
    2: (18.75, 2.6, 15.28, 4.99, 3.93, 2.63, 4.24),
    3: (45.93, 3.0, 20.37, 2.0, 1.83, 5.37, 1.5),
}

ASPHERES = {  # surface: K, A5, A6, A7
    13: (-10.03, -1.652e-05, 0.0, -1.54e-07),
    14: (-4.603, -1.234e-05, 0.0, 7.228e-08),
}  # fmt: skip


def rows(d5, d11, d12, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.931, 1.2, (1.84666, 23.9)),  # 1
        (18.332, 3.76, (1.60311, 60.6)),
        (84.348, 0.25, None),
        (23.8, 2.44, (1.804, 46.6)),
        (88.718, d5, None),  # 5
        (35.178, 0.65, (1.883, 40.8)),
        (5.8, 3.29, None),
        (-18.336, 0.6, (1.60311, 60.6)),
        (18.548, 0.2, None),
        (11.368, 1.48, (1.94595, 18)),  # 10
        (29.301, d11, None),
        (0.0, d12, None),  # 12: stop
        (22.72, 2.69, (1.72903, 54)),
        (-15.316, 0.3, None),
        (-50.081, 0.87, (1.84666, 23.9)),  # 15
        (24.256, 0.86, None),
        (17.077, 4.35, (1.48749, 70.2)),
        (-11.272, 1.8, None),
        (-33.506, 1.49, (1.84666, 23.9)),
        (-12.298, 0.6, (1.60311, 60.6)),  # 20
        (10.427, d21, None),
        (12.998, 3.79, (1.804, 46.6)),
        (-8.716, 0.87, (1.92286, 18.9)),
        (-33.809, d24, None),
        (0.0, 1.94, (1.51633, 64.1)),  # 25
        (0.0, 4.0, None),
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
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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

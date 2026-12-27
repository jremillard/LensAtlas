"""US8253845B2/example-4: zoom lens, 9 elements, 5.17 to 24.38 mm, f/3.93 to 6.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.17, 3.93, 0.3, 8.992, 3.821, 3.159, -0.000101),
    2: (11.23, 4.65, 5.559, 2.859, 3.665, 5.919, -0.000137),
    3: (24.38, 6.07, 11.039, 0.679, 11.016, 3.428, -0.001823),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-3.87695823, 1.7396482e-03, -1.21414862e-02, 3.0571209e-03, -5.75353328e-03, 1.4055522e-03, 1.76925022e-03, -1.59263111e-03, 3.55582903e-04),
    15: (-1.36193739, 3.335564e-03, -1.08618932e-02, 1.16998038e-02, -1.37564791e-02, 5.99016548e-03, 5.22434285e-04, -1.32267356e-03, 3.32171336e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.0365, 0.63, (1.94595, 17.98)),  # 1
        (14.9504, 2.31, (1.83481, 42.71)),
        (0.0, d3, None),
        (248.513, 0.54, (1.90366, 31.32)),
        (4.7366, 1.69, None),  # 5
        (0.0, 0.51, (1.834, 37.16)),
        (9.174, 0.1, None),
        (6.8221, 2.0, (1.94595, 17.98)),
        (37.7298, d9, None),
        (0.0, 0.8, None),  # 10: stop
        (3.5098, 3.01, (1.58313, 59.38)),
        (-9.6664, 0.5, (1.92286, 18.9)),
        (-2755795861.72, 0.2, None),
        (5.0, 0.9, (1.50957, 56.38)),
        (2.9631, d15, None),  # 15
        (8.9999, 1.85, (1.62041, 60.29)),
        (40.0, d17, None),
        (0.0, 0.85, (1.5168, 64.2)),
        (0.0, d19, None),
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

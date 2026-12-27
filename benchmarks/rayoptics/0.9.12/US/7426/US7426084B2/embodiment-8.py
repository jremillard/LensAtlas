"""US7426084B2/embodiment-8: zoom lens, 10 elements, 5.75 to 44.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d10, d16, d19, d21; F/4 is assumed, no result depends on it
    1: (5.75, 4.0, 0.8, 27.0, 1.0, 5.205, 1.095053),
    2: (16.0, 4.0, 8.731, 11.943, 17.531, 3.688, 1.084814),
    3: (44.96, 4.0, 16.0, 1.4, 31.567, 0.334, 1.124233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.58e-05, -2.34e-07, 1.75e-08, -7.34e-11),
    14: (0.0, -4.02e-04, -2.8e-05, 2.61e-06, -1.29e-07),
    17: (0.0, 8.91e-05, 1.14e-06, -6.3e-08, 1.64e-09),
}  # fmt: skip


def rows(d3, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.527, 1.0, (1.84666, 23.8)),  # 1
        (19.21, 4.852, (1.72916, 54.7)),
        (-2048.605, d3, None),
        (82.35, 1.0, (1.834, 37.3)),
        (7.653, 4.047, None),  # 5
        (0.0, 11.0, (1.84666, 23.8)),
        (0.0, 0.135, None),
        (-64.776, 0.8, (1.8047, 41)),
        (50.007, 2.66, (1.84666, 23.8)),
        (-39.632, d10, None),  # 10: stop
        (0.0, 0.9, None),
        (7.092, 1.8, (1.72916, 54.7)),
        (22.978, 1.619, None),
        (9.166, 1.9, (1.66547, 55.2)),
        (11.908, 0.7, (1.84666, 23.8)),  # 15
        (5.08, d16, None),
        (8.796, 2.906, (1.66547, 55.2)),
        (-13.268, 0.8, (1.7552, 27.5)),
        (57.7, d19, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
print(json.dumps(out))

"""US10042144B2/embodiment-2: zoom lens, 8 elements, 18.1 to 51.8 mm, f/3.67 to 7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d13, d17
    1: (18.1, 3.67, 22.95, 7.09, 8.98),
    2: (35.51, 5.32, 6.53, 7.0, 19.09),
    3: (51.8, 7.0, 1.55, 6.26, 29.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.480469, 2.12585e-05, 1.51789e-07, -7.73775e-10, 5.14417e-12),
    6: (-0.658806, 1.05105e-04, 1.75844e-06, -7.89799e-09, 6.29525e-10),
    13: (0.0, 3.1514e-04, 2.92427e-06, 9.052e-08, 0.0),
    17: (0.0, -2.37683e-05, -1.56665e-07, 2.65842e-09, -3.47758e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (387.771, 2.0, (1.85135, 40.1)),  # 1
        (15.233, 2.8, None),
        (16.835, 2.5, (1.92286, 20.9)),
        (26.188, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (9.622, 3.3, (1.58313, 59.4)),
        (34.395, 0.4, None),
        (17.167, 1.9, (1.60311, 60.6)),
        (105.98, 0.8, None),
        (-22.467, 1.1, (1.84666, 23.8)),  # 10
        (54.827, 0.8, None),
        (54.827, 1.7, (1.55332, 71.7)),
        (-23.447, d13, None),
        (-27.978, 2.0, (1.80518, 25.4)),
        (-13.562, 1.5, None),  # 15
        (-10.128, 1.2, (1.76802, 49.2)),
        (-49.739, d17, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))

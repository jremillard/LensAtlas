"""US7460312B2/table-10: zoom lens, 7 elements, 8.1 to 23.15 mm, f/2.9 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d13, d17
    1: (8.1, 2.9, 15.28, 4.99, 3.13, 0.591368),
    2: (13.7, 3.8, 6.94, 10.93, 2.3, 0.590928),
    3: (23.15, 5.5, 1.8, 19.5, 1.3, 0.584736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.6203e-05, -8.2348e-07, 3.7448e-08, -4.5172e-11),
    4: (0.0, -1.8821e-04, -5.371e-07, -7.5388e-10, 5.5213e-11),
    6: (0.0, -4.5726e-04, 3.248e-06, -9.7755e-07, 0.0),
    7: (0.0, 1.0819e-04, 4.5225e-06, -7.8139e-07, 0.0),
    11: (0.0, -5.0747e-05, 3.0417e-06, -5.3035e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1290.007, 0.7, (1.883, 40.8)),  # 1
        (8.454, 2.0, None),
        (19.527, 1.85, (1.83291, 24.1)),
        (-1000.0, d4, None),
        (0.0, 0.6, None),  # 5: stop
        (6.416, 1.85, (1.58636, 60.9)),
        (-24.239, 0.1, None),
        (8.522, 1.6, (1.7725, 49.6)),
        (-16.422, 1.5, (1.8061, 33.3)),
        (3.905, d10, None),  # 10
        (47.492, 2.4, (1.688, 55.8)),
        (-12.987, 0.9, (1.6727, 32.1)),
        (-19.802, d13, None),
        (0.0, 0.9, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 64.1)),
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

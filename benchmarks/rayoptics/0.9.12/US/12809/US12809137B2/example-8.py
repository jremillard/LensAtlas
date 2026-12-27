"""US12809137B2/example-8: zoom lens, 9 elements, 11.73 to 26.97 mm, f/5.11 to 7.43. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d15, d17
    1: (11.73, 5.11, 20.84, 12.49, 1.49),
    2: (16.58, 5.85, 10.93, 12.43, 7.15),
    3: (26.97, 7.43, 1.65, 9.86, 19.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.8964777e-05, 9.9230973e-08, 1.0287633e-10, 1.0082632e-11, -8.5746587e-14),
    6: (0.0, -6.1246923e-05, 2.5957763e-08, 6.1825164e-10, 1.0949247e-11, -1.4831158e-13),
    9: (0.0, 2.8895245e-06, 6.96587e-07, 7.0862634e-08, -2.2426313e-09, 0.0),
    10: (0.0, 7.3488641e-05, 1.6492673e-06, 4.9045973e-08, -1.5099422e-09, 0.0),
    18: (0.0, 3.2980077e-04, 6.78042e-07, -4.0067226e-08, 4.7546341e-10, -2.1384872e-12),
    19: (0.0, 3.4349034e-04, 7.7831456e-07, -1.5671603e-08, 9.3739793e-11, -1.2606162e-13),
}  # fmt: skip


def rows(d8, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.0502, 2.9855, (1.48749, 70.24)),  # 1
        (122.3975, 0.05, None),
        (54.6086, 1.0, (1.755, 52.32)),
        (11.4381, 8.3925, None),
        (-77.3072, 1.1512, (1.54436, 56.03)),  # 5
        (28.2014, 0.5001, None),
        (25.6954, 1.9524, (1.95906, 17.47)),
        (42.0031, d8, None),
        (9.8684, 1.771, (1.66121, 20.35)),
        (13.7826, 0.3581, None),  # 10
        (30.5666, 2.0501, (2.00272, 19.32)),
        (11.7395, 0.1585, None),
        (14.7771, 1.8124, (1.72916, 54.68)),
        (-30.4967, 2.279, None),
        (0.0, d15, None),  # 15: stop
        (41.0204, 2.5005, (1.43875, 94.66)),
        (-28.8036, d17, None),
        (-15.8489, 3.0, (1.54436, 56.03)),
        (-19.9697, 16.73, None),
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

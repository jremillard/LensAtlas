"""US7502172B2/example-16: zoom lens, 7 elements, 6.53 to 19.53 mm, f/3.08 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.53, 3.08, 14.14, 2.35, 2.27),
    2: (11.18, 4.22, 7.02, 6.76, 1.88),
    3: (19.53, 6.0, 1.64, 13.36, 2.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-13.56, -1.30819e-04, -4.39392e-06, 3.95509e-07, -4.29437e-09),
    2: (-4.801, 8.85323e-05, -9.61643e-06, 4.34121e-07, 3.74699e-09),
    3: (-0.486, -8.31598e-04, -2.95169e-05, -1.18596e-06, 0.0),
    11: (-3.079, -7.41409e-04, -2.81216e-06, 1.39026e-06, -4.3141e-08),
    12: (309.973, -4.76487e-04, 2.74533e-05, 8.84682e-07, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-16.722, 0.92, (1.52542, 55.78)),  # 1
        (24.383, d2, None),
        (5.978, 1.78, (1.8061, 40.92)),
        (-7.11, 0.01, (1.56384, 60.67)),
        (-7.11, 1.17, (1.48749, 70.23)),  # 5
        (-25.129, 0.1, None),
        (0.0, 0.2, None),  # 7: stop
        (19.667, 1.34, (1.92286, 18.9)),
        (3.966, d9, None),
        (-72.976, 2.46, (1.52542, 55.78)),  # 10
        (-5.477, d11, None),
        (-71.478, 1.0, (1.52542, 55.78)),
        (58.292, 0.23, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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

"""US8169710B2/example-2: zoom lens, 8 elements, 4.43 to 25.82 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d12, d14
    1: (4.43, 2.58, 17.0, 0.7, 3.8, 2.715),
    2: (10.7, 2.58, 4.984, 1.589, 7.245, 4.754),
    3: (25.82, 2.58, 0.411, 3.411, 19.576, 4.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.25589e-03, 3.61903e-05, -5.8134e-07, 3.6124e-09),
    2: (-0.57495, -1.83831e-03, -8.23173e-06, 2.62835e-06, -9.48249e-08),
    3: (0.250169, -4.11688e-04, -3.91304e-06, 1.28939e-06, -1.82199e-08),
    4: (0.0, -4.37627e-04, 1.38552e-06, 1.01524e-06, -1.05279e-08),
    5: (0.0, 8.09997e-04, 2.11325e-05, 1.2159e-06, -3.57685e-08),
    6: (0.0, 1.60122e-03, 3.98301e-05, 2.17439e-06, -9.11073e-08),
    10: (0.0, -4.9115e-04, -2.90842e-05, 2.68933e-06, -4.32686e-07),
    13: (0.0, 7.17511e-04, -2.30511e-05, 5.17896e-07, -1.25803e-24),
    14: (0.0, 8.66618e-04, -2.7035e-05, 5.66239e-07, -4.28697e-26),
}  # fmt: skip


def rows(d4, d9, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.994, 1.0, (1.76802, 49.24)),  # 1: stop
        (3.807, 2.5, None),
        (9.707, 1.3, (1.92286, 20.88)),
        (14.95, d4, None),
        (6.346, 1.165, (1.82114, 24.06)),  # 5
        (9.371, 0.15, None),
        (5.587, 0.78, (1.84666, 23.78)),
        (3.6, 2.305, (1.497, 81.61)),
        (-10.11, d9, None),
        (8.998, 0.561, (1.58913, 61.25)),  # 10
        (-12.85, 0.599, (1.7495, 35.04)),
        (4.852, d12, None),
        (-246.253, 1.55, (1.82114, 24.06)),
        (-15.162, d14, None),
        (0.0, 0.3, (1.5168, 64.2)),  # 15
        (0.0, 0.72, None),
        (0.0, 0.5, (1.55671, 58.562)),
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
print(json.dumps(out))

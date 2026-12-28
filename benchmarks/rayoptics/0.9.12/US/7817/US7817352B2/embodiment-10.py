"""US7817352B2/embodiment-10: zoom lens, 8 elements, 6.34 to 18.08 mm, f/1.96 to 3.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d20
    1: (6.34, 1.96, 14.0, 7.59, 0.505983),
    2: (10.72, 2.56, 5.92, 11.45, 0.507914),
    3: (18.08, 3.56, 1.15, 17.93, 0.529106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 9.57722e-04, -6.34113e-05, 2.14801e-06, -3.421e-08, 2.15103e-10),
    2: (0.0, 7.56659e-04, -6.70163e-05, 1.68608e-07, 7.76286e-08, -1.91822e-09),
    9: (0.0, -1.40806e-04, 3.06302e-06, -1.81087e-07, 3.31558e-09, 0.0),
    10: (0.0, 9.68134e-04, -3.49836e-06, -7.95269e-08, 5.61073e-09, 0.0),
    15: (0.0, -2.91282e-03, 3.46542e-04, -1.0658e-05, 0.0, 0.0),
    16: (0.0, -3.01357e-03, 2.99577e-04, -4.82336e-06, -1.55216e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.462, 0.73, (1.80139, 45.45)),  # 1
        (5.886, 3.15, None),
        (10.18, 1.74, (1.80518, 25.46)),
        (33.752, 1.57, None),
        (-10.151, 0.6, (1.713, 53.93)),  # 5
        (-43.539, d6, None),
        (9.569, 1.96, (1.48749, 70.45)),  # 7: stop
        (-169.263, 0.1, None),
        (6.063, 2.3, (1.497, 81.61)),
        (251.755, 0.27, None),  # 10
        (9.793, 0.44, (2.1312, 24.07)),
        (5.562, 2.0, None),
        (-29.901, 1.19, (1.58144, 40.89)),
        (-9.099, d14, None),
        (-28.509, 0.77, (1.80139, 45.45)),  # 15
        (-100.0, 0.5, None),
        (0.0, 0.64, (1.54892, 69.76)),
        (0.0, 0.64, None),
        (0.0, 0.64, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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

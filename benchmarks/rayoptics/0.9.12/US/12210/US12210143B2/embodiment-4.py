"""US12210143B2/embodiment-4: zoom lens, 5 elements, 9.52 to 14.52 mm, f/2.86 to 4.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d8, d12
    1: (9.52, 2.86, 5.651, 2.404, 0.551),
    2: (14.52, 4.4, 2.315, 0.635, 5.656),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.47039, -1.70916e-03, -3.01991e-04, 4.16107e-05, -5.85951e-06, 6.75657e-07, -4.56855e-08, 1.23129e-09, 0.0),
    3: (-7.04709, -2.49685e-03, -2.38218e-03, 6.72303e-04, -1.09749e-04, 1.04102e-05, -5.47784e-07, 1.4179e-08, -1.20891e-10),
    4: (-5.50468, 5.80242e-03, -3.52501e-03, 1.28626e-03, -2.83551e-04, 3.35745e-05, -2.34099e-06, 9.6736e-08, -1.76914e-09),
    5: (4.42014, 6.39873e-03, -2.10834e-03, 9.86225e-04, -2.65194e-04, 3.31617e-05, -2.01827e-06, 5.03902e-08, 0.0),
    7: (0.48638, 1.69816e-03, 1.34105e-04, 3.71819e-04, -1.41589e-04, 3.74711e-05, -2.7018e-06, 0.0, 0.0),
    8: (0.0, 9.00309e-03, 2.82213e-04, 1.36311e-03, -8.05943e-04, 2.81941e-04, -3.11754e-05, 0.0, 0.0),
    9: (0.0, 1.3082e-02, -5.20374e-04, 6.26379e-04, -5.99953e-04, 2.23634e-04, -2.66222e-05, 0.0, 0.0),
    10: (0.0, 7.50102e-03, 1.29378e-03, -3.26277e-04, 5.13069e-05, -2.65206e-05, 8.16579e-06, 0.0, 0.0),
    11: (0.0, -1.73148e-02, 3.44253e-03, -6.10845e-04, -5.35728e-05, 4.26081e-05, -8.25974e-06, 1.0435e-06, 0.0),
    12: (-11.4345, -9.08696e-03, 1.64979e-03, -6.21169e-05, -1.73188e-04, 6.7161e-05, -1.03954e-05, 6.17749e-07, 0.0),
}  # fmt: skip


def rows(d5, d8, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, -0.245, None),  # 1
        (7.555, 1.729, (1.545, 56.1)),
        (6.8183, 0.526, None),
        (15.6872, 0.6, (1.614, 25.6)),
        (16.6233, d5, None),  # 5
        (0.0, -0.359, None),  # 6: stop
        (3.3809, 1.339, (1.544, 56)),
        (200.4008, d8, None),
        (-4.4079, 1.5, (1.705, 14)),
        (-5.8972, 0.918, None),  # 10
        (0.0, 1.5, (1.544, 56)),
        (5.403, d12, None),
        (0.0, 0.21, (1.517, 64.2)),
        (0.0, 0.6, None),
    ]


ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

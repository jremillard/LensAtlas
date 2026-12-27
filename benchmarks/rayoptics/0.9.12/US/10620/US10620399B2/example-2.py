"""US10620399B2/example-2: zoom lens, 23 elements, 20.62 to 119.41 mm, f/3.31 to 3.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d14, d21, d24
    1: (20.62, 3.31, 1.0, 49.91, 12.04),
    2: (59.81, 3.31, 41.46, 8.08, 13.41),
    3: (119.41, 3.3, 56.83, 4.34, 1.78),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, -7.0268357e-07, -2.8254006e-07, 1.9442811e-07, -1.0869783e-08, -6.5332158e-09, 1.0648429e-09, 8.0520025e-12, -1.2814263e-11, 6.6704958e-13, 5.0970812e-14, -5.3557213e-15, -3.088777e-18, 1.5245419e-17, -4.157572e-19, -1.2158029e-20, 6.9438881e-22, -8.1994339e-24),
}  # fmt: skip


def rows(d14, d21, d24):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.92719, 2.53098, (1.772499, 49.6)),  # 1
        (47.04979, 22.24446, None),
        (-170.66128, 2.2, (1.63246, 63.77)),
        (206.04456, 0.38503, None),
        (71.99393, 4.45167, (1.89286, 20.36)),  # 5
        (102.54612, 6.82807, None),
        (196.27328, 2.20005, (1.772499, 49.6)),
        (103.84467, 11.1211, (1.43875, 94.66)),
        (-171.05234, 14.89014, None),
        (96.08666, 2.19923, (1.85478, 24.8)),  # 10
        (58.74401, 15.9333, (1.43875, 94.66)),
        (-103.69633, 0.12, None),
        (75.26293, 6.27475, (1.695602, 59.05)),
        (827.30524, d14, None),
        (72.65286, 1.38, (1.854, 40.38)),  # 15
        (25.93821, 6.72575, None),
        (-41.69691, 1.0507, (1.592824, 68.62)),
        (37.57713, 4.486, None),
        (44.63168, 5.32952, (1.592701, 35.31)),
        (-52.52729, 1.0509, (1.592824, 68.62)),  # 20
        (-121.55768, d21, None),
        (-42.058, 1.04975, (1.63246, 63.77)),
        (39.59542, 4.12871, (1.625882, 35.7)),
        (-246.96103, d24, None),
        (0.0, 1.39983, None),  # 25: stop
        (140.4479, 3.12682, (1.9165, 31.6)),
        (-89.38492, 0.20011, None),
        (28.98877, 8.21954, (1.496999, 81.54)),
        (-42.61188, 1.1, (1.910823, 35.25)),
        (90.28815, 5.81177, None),  # 30
        (39.25421, 6.59993, (1.749497, 35.28)),
        (-89.09971, 1.37631, None),
        (139.77728, 1.13913, (1.900433, 37.37)),
        (17.41563, 9.99924, (1.695602, 59.05)),
        (-724.38203, 0.12001, None),  # 35
        (29.98468, 6.6782, (1.43875, 94.66)),
        (-24.61428, 2.0, (1.953748, 32.32)),
        (25.83563, 20.39478, None),
        (47.76648, 5.13049, (1.720467, 34.71)),
        (-176.41808, 0.0, None),  # 40
        (0.0, 2.3, (1.51633, 64.14)),
        (0.0, 34.52368, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
print(json.dumps(out))

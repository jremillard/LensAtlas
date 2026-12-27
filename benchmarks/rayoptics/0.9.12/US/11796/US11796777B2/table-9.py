"""US11796777B2/table-9: zoom lens, 16 elements, 6.756 to 155.889 mm, f/1.65 to 4.99. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d20, d23, d25, d28
    1: (6.756, 1.6473, 0.955, 37.5827, 1.4206, 14.6753, 0.1219, 10.2161),
    2: (78.6762, 4.376, 32.31, 6.2275, 13.7269, 5.7776, 0.12, 6.8089),
    3: (155.8895, 4.99, 37.2374, 1.3, 9.6969, 13.0033, 0.1237, 3.6095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-7.28804, 7.13671e-05, -1.24806e-06, -2.35518e-08, 3.6152e-10, -1.1382e-12),
    14: (10.0, 1.07445e-04, -1.90718e-06, 5.73782e-10, -3.95909e-11, 1.53642e-12),
    16: (-0.302312, -1.17753e-05, -1.98743e-07, 2.01342e-09, -1.78226e-12, 0.0),
    17: (3.34844, 4.05294e-05, -1.53849e-07, 2.10931e-09, -1.10167e-12, 0.0),
    24: (-0.7987, -1.27588e-05, 2.64659e-07, -3.23247e-09, 1.0216e-10, -2.4657e-12),
    25: (-1.47948, 9.04669e-05, -2.78129e-07, -1.15104e-08, 3.25362e-10, -4.29435e-12),
}  # fmt: skip


def rows(d7, d14, d20, d23, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.8777, 1.1, (1.84666, 23.78)),  # 1
        (57.2759, 6.3, (1.497, 81.61)),
        (-1000.0, 0.15, None),
        (53.5714, 5.05, (1.497, 81.61)),
        (414.6051, 0.15, None),  # 5
        (43.6276, 3.2, (1.6968, 55.46)),
        (78.0373, d7, None),
        (49.8365, 0.7, (1.91082, 35.25)),
        (12.1159, 3.8921, None),
        (-62.7416, 0.7, (1.90043, 37.37)),  # 10
        (14.0, 3.3, (1.98612, 16.48)),
        (230.7878, 1.1841, None),
        (-26.6038, 0.8, (1.8537, 40.6)),
        (-500.0, d14, None),
        (0.0, 0.6, None),  # 15: stop
        (29.9972, 3.8, (1.59201, 67.02)),
        (-35.1871, 0.15, None),
        (19.2664, 0.6, (1.92286, 18.9)),
        (14.5901, 6.0, (1.437, 95.1)),
        (-24.5513, d20, None),  # 20
        (-53.0433, 1.7, (1.95906, 17.47)),
        (-25.8545, 0.6, (1.6968, 55.46)),
        (15.1417, d23, None),
        (25.6779, 4.0, (1.59201, 67.02)),
        (-13.2002, d25, None),  # 25
        (-26.2925, 0.6, (1.83481, 42.72)),
        (12.1482, 5.95, (1.55032, 75.5)),
        (-14.197, d28, None),
        (0.0, 2.4, (1.5168, 64.2)),
        (0.0, 1.6809, None),  # 30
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

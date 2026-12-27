"""US9086562B2/example-1: zoom lens, 13 elements, 28.84 to 72.78 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d3, d12, d22, d24, d26
    1: (28.84, 4.12, 1.0, 14.778, 4.5, 7.798, 27.189),
    2: (45.5, 4.12, 13.119, 6.57, 4.457, 7.84, 34.139),
    3: (72.78, 4.12, 22.424, 1.5, 2.0, 10.298, 48.504),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.8837e-06, -1.2798e-08, 3.5641e-11, -3.8705e-14),
    11: (0.0, 1.0076e-06, 2.487e-09, -1.2103e-11, -1.913e-13),
    13: (0.0, -1.0731e-05, -1.8028e-07, 1.748e-09, -3.9299e-12),
    14: (0.0, -7.9789e-06, -1.524e-07, 1.4243e-09, -2.878e-12),
    21: (0.0, -2.202e-05, -3.5095e-08, 6.3239e-10, -3.946e-12),
    22: (0.0, 2.5336e-05, -1.0943e-07, 9.7663e-10, -4.5113e-12),
    24: (0.0, -8.3678e-06, 6.5596e-08, -1.6761e-10, -5.3066e-13),
}  # fmt: skip


def rows(d3, d12, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.713, 1.8, (1.85505, 23.78)),  # 1
        (31.963, 10.992, (1.59489, 68.62)),
        (169.433, d3, None),
        (82.966, 0.1, (1.54285, 45)),
        (62.311, 1.2, (1.7469, 49.22)),  # 5
        (13.479, 6.286, None),
        (-101.607, 0.9, (1.80932, 39.64)),
        (38.37, 0.577, None),
        (26.334, 3.796, (1.85505, 23.78)),
        (-121.299, 2.258, None),  # 10
        (-26.549, 0.9, (1.81081, 40.73)),
        (-47.78, d12, None),
        (173.731, 2.414, (1.59412, 67.02)),
        (-38.54, 2.5, None),
        (0.0, 1.5, None),  # 15: stop
        (17.775, 2.901, (1.59489, 68.62)),
        (32.958, 2.898, None),
        (-72.257, 0.8, (1.91048, 31.31)),
        (20.272, 3.0, (1.56605, 60.83)),
        (188.332, 2.812, None),  # 20
        (30.819, 5.0, (1.6998, 55.46)),
        (-22.823, d22, None),
        (4675.723, 0.8, (1.59412, 67.02)),
        (25.458, d24, None),
        (0.0, 0.8, (1.51872, 64.2)),  # 25
        (0.0, d26, None),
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

"""US9042030B2/embodiment-2: zoom lens, 14 elements, 24.73 to 67.91 mm, f/4.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21, d26
    1: (24.73, 4.68, 0.8, 23.72, 5.58, 6.19, 19.549682),
    2: (46.25, 4.68, 17.88, 8.4, 3.22, 8.55, 32.863751),
    3: (67.91, 4.68, 31.0, 2.07, 2.0, 9.77, 42.589725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-8.058, -5.7046e-08, -6.52058e-09, 7.91579e-12, 4.79709e-15),
    5: (0.0, -2.00993e-06, 8.303e-09, -1.61384e-10, 6.77602e-14),
    11: (0.0, -7.33069e-06, -4.023e-07, 6.10524e-09, -2.95338e-11),
    12: (0.0, 1.02927e-05, -4.65177e-07, 8.48917e-09, -4.18514e-11),
    14: (0.0, 1.86776e-06, 9.22479e-08, -1.77823e-09, 1.00263e-11),
    18: (0.0, -1.6027e-05, 3.97735e-08, -4.30743e-10, 2.22297e-12),
    19: (0.0, 4.01345e-06, 2.99567e-08, -5.57328e-10, 2.22913e-12),
    20: (0.0, 5.74095e-06, -4.23709e-09, -8.91308e-10, 2.95081e-12),
    21: (0.0, 7.57849e-06, -2.78686e-08, -7.64401e-10, 2.60881e-12),
}  # fmt: skip


def rows(d3, d9, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.07, 1.9, (1.8467, 23.78)),  # 1
        (63.15, 8.62, (1.618, 63.39)),
        (3540.43, d3, None),
        (110.93, 1.2, (1.882, 37.22)),
        (17.35, 6.99, None),  # 5
        (-172.53, 0.8, (1.8042, 46.5)),
        (51.96, 0.4, None),
        (30.98, 3.8, (1.9229, 20.88)),
        (597.12, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (29.41, 1.74, (1.8514, 40.1)),
        (41.82, 3.16, None),
        (198.08, 2.06, (1.6935, 53.2)),
        (-85.8, 1.91, None),
        (-92.26, 0.95, (1.7552, 27.53)),  # 15
        (18.23, 4.59, (1.497, 81.61)),
        (-47.16, 4.41, None),
        (68.2, 5.17, (1.7738, 47.17)),
        (-22.38, d19, None),
        (61.66, 0.8, (1.6968, 55.46)),  # 20
        (23.05, d21, None),
        (-183.84, 2.26, (1.7725, 49.62)),
        (-80.0, 0.9, (1.6584, 50.85)),
        (125.88, 2.36, None),
        (-66.46, 1.0, (1.4875, 70.44)),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

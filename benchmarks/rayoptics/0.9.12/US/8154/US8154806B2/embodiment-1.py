"""US8154806B2/embodiment-1: zoom lens, 8 elements, 5.59 to 30.18 mm, f/2.89 to 5.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d14, d16, d20
    1: (5.59, 2.89, 1.05, 21.01, 7.01, 1.36, 1.231125),
    2: (14.22, 4.21, 10.88, 6.54, 10.57, 3.96, 1.249252),
    3: (30.18, 5.89, 17.86, 1.16, 21.16, 5.16, 1.296497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-25.7862, 8.92397e-07, -3.59355e-08, 2.2412e-10, 1.59301e-14),
    4: (-438949.0, 5.04189e-05, -1.40263e-06, 9.10798e-10, -9.40047e-12),
    5: (-0.0588638, -3.10606e-04, 4.32625e-06, 8.70835e-08, -8.91268e-09),
    6: (-0.73042, -3.69138e-04, 5.12918e-06, 5.43993e-08, -2.46468e-09),
    7: (-1.68898, -3.60528e-04, 1.04839e-06, 5.52864e-08, -1.81285e-09),
    9: (0.278651, -5.44811e-04, -1.62341e-05, -8.74172e-07, -6.47382e-08),
    10: (-48.4672, 1.23662e-05, -8.98014e-06, -4.33506e-07, -6.77911e-08),
    15: (-7.40304, -3.20456e-04, -3.99343e-06, 2.3428e-08, 9.93317e-09),
    16: (-32.0274, -8.83431e-04, 4.43177e-06, 1.38524e-07, 5.30069e-09),
}  # fmt: skip


def rows(d3, d7, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (125.217, 2.42, (1.8275, 51.5)),  # 1
        (-44.785, 0.1, (1.62524, 25.2)),
        (-131.025, d3, None),
        (-4374.26, 0.8, (1.975, 39.5)),
        (6.723, 1.92, None),  # 5
        (11.042, 1.93, (2.14353, 17.8)),
        (19.55, d7, None),
        (0.0, 0.6, None),  # 8: stop
        (6.088, 1.74, (1.603, 65.4)),
        (-37.905, 0.1, None),  # 10
        (5.05, 1.03, (1.497, 81.5)),
        (7.289, 0.5, (1.80518, 25.4)),
        (3.659, 0.87, None),
        (0.0, d14, None),
        (12.524, 1.6, (1.755, 71.5)),  # 15
        (41.812, d16, None),
        (0.0, 0.6, (1.51633, 64.1)),
        (0.0, 0.9, None),
        (0.0, 0.4, (1.51633, 64.1)),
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

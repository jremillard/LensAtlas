"""US7872808B2/embodiment-6: zoom lens, 8 elements, 5 to 43 mm, f/2.61 to 5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.0, 2.61, 0.66, 22.33, 7.9, 1.36, 1.49252),
    2: (18.03, 4.0, 9.59, 5.2, 13.84, 5.35, 1.516944),
    3: (43.0, 5.69, 18.27, 0.87, 25.66, 5.77, 1.586096),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.8466, 2.87228e-06, -8.79263e-09, 2.51719e-10, -1.54032e-12),
    4: (0.0, 5.3728e-05, -9.08964e-07, -3.68035e-09, 5.08614e-12),
    5: (-0.119849, -2.98474e-04, 7.05238e-06, 3.60471e-08, -7.80864e-09),
    6: (0.0, -3.75392e-04, 5.73545e-06, 5.14023e-08, -1.63039e-09),
    7: (0.0, -3.67488e-04, 2.20513e-06, 7.67983e-08, -1.71934e-09),
    9: (0.345515, -6.33851e-04, -1.32764e-05, -5.92384e-07, 0.0),
    10: (-16.1756, 1.15946e-04, -1.38644e-06, 0.0, 0.0),
    14: (-5.73577, -3.1246e-04, -2.91859e-06, -1.2131e-08, -2.71496e-09),
    15: (0.0, -7.57966e-04, 2.24396e-06, -1.2451e-08, -2.64574e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.101, 2.72, (1.8352, 53)),  # 1
        (-37.751, 0.05, (1.62524, 25.2)),
        (-76.547, d3, None),
        (-79.361, 0.8, (1.975, 39.5)),
        (6.667, 1.72, None),  # 5
        (11.421, 1.93, (2.2326, 16.9)),
        (19.378, d7, None),
        (0.0, -0.6, None),  # 8: stop
        (5.955, 1.74, (1.56907, 71.3)),
        (-26.905, 0.1, None),  # 10
        (4.894, 1.03, (1.497, 81.5)),
        (6.594, 0.5, (1.84666, 23.8)),
        (3.662, d13, None),
        (12.826, 1.6, (1.864, 40.6)),
        (34.161, d15, None),  # 15
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d17, None),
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

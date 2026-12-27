"""US7426085B2/embodiment-7: zoom lens, 12 elements, 5.6 to 55.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 20.267, 5.526, 10.599, 1.079937),
    2: (17.78, 4.0, 12.574, 7.84, 8.652, 19.899, 1.059977),
    3: (55.93, 4.0, 23.811, 2.1, 16.101, 18.19, 1.052797),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.22313, -7.05665e-05, -1.97008e-07, 1.70601e-09, -1.1047e-09),
    15: (0.33721, -1.01046e-04, 2.1424e-07, -4.25979e-08, 6.80283e-10),
    20: (0.163894, -8.99328e-05, 4.44281e-07, -1.57646e-08, -7.6351e-11),
}  # fmt: skip


def rows(d5, d13, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.244, 1.0, (1.84666, 23.78)),  # 1
        (25.6, 4.6, (1.497, 81.61)),
        (0.0, 0.15, None),
        (33.555, 3.466, (1.7725, 49.65)),
        (88.232, d5, None),  # 5
        (88.232, 0.65, (1.834, 37.35)),
        (7.251, 2.602, None),
        (0.0, 9.0, (1.62299, 58.11)),
        (0.0, 0.756, None),
        (-17.065, 0.8, (1.6516, 58.44)),  # 10
        (21.795, 0.65, None),
        (202.579, 1.9, (2.0017, 20.65)),
        (-27.925, d13, None),  # 13: stop
        (0.0, 1.8, None),
        (11.307, 2.044, (1.74993, 45.37)),  # 15
        (-208.237, 2.797, None),
        (10.178, 1.778, (1.6516, 58.44)),
        (-111.193, 0.622, (1.80518, 25.46)),
        (6.726, d19, None),
        (11.582, 1.8, (1.5145, 63.05)),  # 20
        (53.706, d21, None),
        (13.644, 2.15, (1.6968, 55.48)),
        (-13.644, 0.6, (1.80518, 25.46)),
        (-59.885, 0.5, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 25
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

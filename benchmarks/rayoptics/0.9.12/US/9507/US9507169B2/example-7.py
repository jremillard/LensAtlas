"""US9507169B2/example-7: zoom lens, 13 elements, 72.14 to 203.68 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d20, d24
    1: (72.14, 4.12, 1.5, 22.067, 12.61, 15.515, 18.126),
    2: (120.11, 4.12, 58.779, 19.437, 6.344, 21.781, 13.406),
    3: (203.68, 4.12, 76.541, 1.5, 2.495, 25.63, 18.706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -1.2265e-05, -1.4384e-08, -2.0345e-11, 1.254e-13),
    18: (0.0, 7.1272e-06, -2.6106e-08, 7.0501e-11, -2.2784e-13),
}  # fmt: skip


def rows(d5, d10, d18, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.51, 3.402, (1.7725, 49.62)),  # 1
        (471.503, 0.2, None),
        (138.72, 1.5, (1.6727, 32.17)),
        (62.298, 6.028, (1.497, 81.61)),
        (1557.77, d5, None),  # 5
        (717.948, 1.0, (1.9108, 35.25)),
        (18.413, 4.239, (1.9212, 23.96)),
        (82.689, 1.72, None),
        (-64.356, 1.0, (1.834, 37.35)),
        (284.447, d10, None),  # 10
        (29.555, 3.776, (1.834, 37.35)),
        (281.869, 1.743, None),
        (0.0, 1.0, None),  # 13: stop
        (32.617, 4.383, (1.5168, 64.2)),
        (-52.916, 1.0, (1.9037, 31.31)),  # 15
        (25.397, 2.156, None),
        (26.659, 4.98, (1.4971, 81.56)),
        (-36.927, d18, None),
        (195.033, 1.0, (1.497, 81.61)),
        (29.174, d20, None),  # 20
        (-81.984, 2.732, (1.8467, 23.78)),
        (-38.884, 14.268, None),
        (-26.41, 1.0, (1.4875, 70.44)),
        (-964.49, d24, None),
        (0.0, 2.0, (1.5168, 64.2)),  # 25
        (0.0, 1.0, None),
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

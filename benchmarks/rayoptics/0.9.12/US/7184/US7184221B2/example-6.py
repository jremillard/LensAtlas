"""US7184221B2/example-6: zoom lens, 24 elements, 28.8 to 339.99 mm, f/3.59 to 5.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d22, d27, d35, d41
    1: (28.8, 3.59, 1.8, 43.28, 1.9, 15.72, 1.1, 6.06),
    2: (339.99, 5.66, 78.19, 1.0, 15.13, 2.5, 2.0, 39.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    42: (0.0, 2.56098e-06, 1.61592e-09, -1.18901e-12),
}  # fmt: skip


def rows(d5, d14, d22, d27, d35, d41):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (119.245, 3.0, (1.834, 37.2)),  # 1
        (69.427, 8.31, (1.496999, 81.6)),
        (2874.028, 0.15, None),
        (81.906, 6.94, (1.496999, 81.6)),
        (1860.891, d5, None),  # 5
        (197.63, 1.9, (1.772499, 49.6)),
        (22.885, 6.75, None),
        (-142.776, 1.6, (1.834807, 42.7)),
        (48.995, 0.15, None),
        (36.01, 4.52, (1.698947, 30.1)),  # 10
        (-364.028, 2.34, None),
        (-38.722, 1.4, (1.834807, 42.7)),
        (63.605, 3.4, (1.84666, 23.9)),
        (-115.913, d14, None),
        (0.0, 1.4, None),  # 15: stop
        (151.712, 1.5, (1.805181, 25.4)),
        (49.354, 4.73, (1.48749, 70.2)),
        (-58.993, 0.15, None),
        (86.284, 2.99, (1.48749, 70.2)),
        (-132.595, 0.15, None),  # 20
        (46.167, 3.35, (1.572501, 57.7)),
        (-923.062, d22, None),
        (-145.199, 1.5, (1.651597, 58.5)),
        (143.348, 1.71, None),
        (-68.339, 1.5, (1.622992, 58.2)),  # 25
        (30.247, 3.6, (1.805181, 25.4)),
        (147.328, d27, None),
        (281.611, 1.5, (1.84666, 23.9)),
        (35.008, 6.33, (1.48749, 70.2)),
        (-42.191, 0.15, None),  # 30
        (122.418, 3.25, (1.517417, 52.4)),
        (-104.441, 0.15, None),
        (38.319, 6.6, (1.496999, 81.5)),
        (-45.455, 1.5, (1.806098, 41)),
        (-109.278, d35, None),  # 35
        (116.121, 1.5, (1.834807, 42.7)),
        (20.308, 0.54, None),
        (21.236, 9.37, (1.620041, 36.3)),
        (-29.161, 0.15, None),
        (-31.343, 1.8, (1.712995, 53.9)),  # 40
        (31.521, d41, None),
        (201.994, 4.0, (1.48749, 70.2)),
        (-248.556, 38.970635, None),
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

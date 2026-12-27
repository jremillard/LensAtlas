"""US10663842B2/table-2: zoom lens, 18 elements, 22.75 to 39.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d22, d28, d32; F/4 is assumed, no result depends on it
    1: (22.75, 4.0, 30.41, 3.64, 3.62, 41.54, 5.55, 6.87, 7.92),
    2: (39.95, 4.0, 6.69, 19.9, 15.27, 5.89, 2.0, 19.05, 30.74),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.46215e-06, -4.32383e-09, 5.42399e-12, -6.22502e-15, 5.42675e-18, -2.81161e-21, 6.35823e-25),
    3: (0.0, -3.84084e-06, 1.14932e-09, -4.29521e-13, -6.27667e-17, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (823.76, 3.0, (1.516, 64.1)),  # 1
        (64.3, 10.44, None),
        (55.96, 3.0, (1.773, 49.6)),
        (34.3, 14.14, None),
        (-231.38, 2.1, (1.497, 81.5)),  # 5
        (76.89, 8.98, None),
        (-41.34, 2.0, (1.497, 81.5)),
        (-1088.75, 2.0, None),
        (453.13, 6.49, (1.694, 50.8)),
        (-61.85, d10, None),  # 10
        (84.82, 5.13, (1.678, 55.3)),
        (-180.02, d12, None),
        (68.91, 5.64, (1.717, 29.5)),
        (-106.51, 1.82, (1.805, 25.5)),
        (382.04, d15, None),  # 15
        (-437.78, 1.6, (1.717, 47.9)),
        (52.09, d17, None),  # 17: stop
        (0.0, 7.22, None),
        (-35.0, 1.6, (1.606, 43.7)),
        (-207.39, 0.75, None),  # 20
        (103.61, 5.57, (1.808, 22.8)),
        (-64.92, d22, None),
        (-209.02, 1.8, (1.855, 24.8)),
        (59.0, 7.54, (1.516, 64.1)),
        (-59.0, 1.0, None),  # 25
        (-508.97, 8.56, (1.607, 56.8)),
        (-28.99, 2.0, (1.855, 24.8)),
        (-85.44, d28, None),
        (154.13, 9.15, (1.439, 94.7)),
        (-43.07, 2.0, None),  # 30
        (-42.27, 2.1, (1.673, 38.2)),
        (-79.35, d32, None),
        (80.48, 4.81, (1.946, 18)),
        (239.65, 4.5, None),
        (0.0, 38.7, (1.516, 64)),  # 35
        (0.0, 19.5, (1.841, 25)),
        (0.0, 9.76, None),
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
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))

"""US9086562B2/example-3: zoom lens, 13 elements, 28.84 to 72.77 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d3, d12, d22, d24, d26
    1: (28.84, 4.12, 1.0, 16.841, 8.387, 7.639, 25.0),
    2: (45.5, 4.12, 14.9, 7.54, 7.973, 8.052, 32.411),
    3: (72.77, 4.12, 27.265, 1.5, 2.0, 14.026, 45.868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.0546e-06, -1.7334e-08, -1.8301e-11, -1.8655e-14),
    11: (0.0, 1.439e-05, 5.5009e-08, -3.2665e-10, 3.686e-12),
    13: (0.0, -1.9661e-05, -1.4548e-07, 2.5632e-09, -2.9517e-11),
    14: (0.0, -1.4865e-05, -1.1865e-07, 2.1201e-09, -2.5218e-11),
    21: (0.0, -2.9002e-05, 7.7558e-08, -3.1421e-10, 3.8183e-13),
    22: (0.0, 1.1577e-05, 4.4953e-09, 1.5574e-10, -8.4765e-13),
    24: (0.0, -1.9843e-06, 1.717e-08, 2.9567e-11, -1.2916e-13),
}  # fmt: skip


def rows(d3, d12, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.216, 1.8, (1.85505, 23.78)),  # 1
        (36.564, 10.123, (1.59489, 68.62)),
        (178.753, d3, None),
        (54.695, 0.08, (1.5529, 45)),
        (51.974, 1.2, (1.7469, 49.22)),  # 5
        (12.716, 6.868, None),
        (178.488, 0.9, (1.80932, 39.64)),
        (59.518, 0.5, None),
        (30.758, 3.36, (1.85505, 23.78)),
        (-192.704, 0.821, None),  # 10
        (-42.293, 0.9, (1.81081, 40.73)),
        (326.416, d12, None),
        (154.68, 2.5, (1.59412, 67.02)),
        (-34.245, 2.5, None),
        (0.0, 1.5, None),  # 15: stop
        (17.749, 3.38, (1.59489, 68.62)),
        (26.537, 3.314, None),
        (-39.647, 0.8, (1.91048, 31.31)),
        (24.708, 1.709, (1.56605, 60.83)),
        (51.79, 1.978, None),  # 20
        (33.692, 5.3, (1.6998, 55.46)),
        (-19.843, d22, None),
        (60.088, 0.8, (1.62518, 58.16)),
        (30.044, d24, None),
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

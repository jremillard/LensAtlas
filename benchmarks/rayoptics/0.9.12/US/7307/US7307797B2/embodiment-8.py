"""US7307797B2/embodiment-8: zoom lens, 12 elements, 5.55 to 53.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d27; F/4 is assumed, no result depends on it
    1: (5.55, 4.0, 1.7776, 19.7024, 6.4473, 8.4841, 1.095868),
    2: (17.24, 4.0, 10.6812, 7.4376, 8.8724, 18.3238, 1.052347),
    3: (53.24, 4.0, 20.114, 1.5, 18.0, 15.1335, 1.101399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-5.1214, 2.1879e-04, 2.8061e-06, -2.6918e-08, 1.7724e-09),
    18: (0.0, -2.5395e-04, -2.6126e-06, -1.5953e-07, 2.6553e-09),
    21: (0.24552, -7.0577e-05, 3.758e-07, -2.0239e-08, 1.7546e-10),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.13, 0.95, (1.84666, 23.78)),  # 1
        (24.853, 4.5, (1.48749, 70.45)),
        (0.0, 0.15, None),
        (25.187, 3.0, (1.7725, 49.65)),
        (94.92, d5, None),  # 5
        (94.92, 0.6305, (1.83481, 42.72)),
        (6.014, 3.5532, None),
        (0.0, 4.365, (1.62299, 58.17)),
        (0.0, 4.365, (1.62299, 58.17)),
        (0.0, 0.307, None),  # 10
        (-19.577, 0.6984, (1.60602, 57.44)),
        (16.652, 0.3012, None),
        (36.72, 1.94, (1.84666, 23.78)),
        (-27.011, d14, None),  # 14: stop
        (0.0, 1.746, None),  # 15
        (9.622, 1.94, (1.8061, 40.73)),
        (213.444, 2.1637, None),
        (11.396, 1.94, (1.66547, 55.18)),
        (-14.883, 0.582, (1.80518, 25.46)),
        (6.965, d20, None),  # 20
        (12.084, 1.649, (1.51443, 63.28)),
        (27.615, d22, None),
        (13.538, 2.231, (1.6968, 55.48)),
        (-13.538, 0.582, (1.7552, 27.52)),
        (-31.899, 0.8859, None),  # 25
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d27, None),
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

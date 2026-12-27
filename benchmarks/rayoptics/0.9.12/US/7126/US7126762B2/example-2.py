"""US7126762B2/example-2: zoom lens, 8 elements, 6.24 to 36.16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (6.24, 4.0, 0.7, 20.187, 5.915, 4.32, 1.104429),
    2: (15.27, 4.0, 6.421, 7.561, 12.922, 5.211, 1.088168),
    3: (36.16, 4.0, 9.988, 1.3, 29.736, 4.434, 1.085497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.30261e-04, 1.79179e-05, -2.89278e-07, 1.89017e-09),
    6: (0.0, -6.46217e-04, 2.15716e-05, -4.03219e-07, 2.95978e-09),
    12: (0.0, -6.20192e-04, -1.83542e-05, -5.66499e-07, 1.47856e-08),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.815, 2.5, (1.6968, 55.48)),  # 1
        (-261.094, d2, None),
        (95.152, 0.9, (1.8061, 33.27)),
        (8.188, 2.704, None),
        (-320.778, 1.1, (1.60602, 57.44)),  # 5
        (8.503, 0.72, None),
        (10.583, 2.0, (1.84666, 23.78)),
        (49.402, d8, None),  # 8: stop
        (0.0, 0.81, None),
        (6.633, 1.62, (1.6968, 55.48)),  # 10
        (0.0, 0.875, None),
        (9.18, 1.71, (1.66547, 55.18)),
        (-1348.198, 0.54, (1.80518, 25.46)),
        (4.957, d14, None),
        (11.676, 1.935, (1.8061, 40.73)),  # 15
        (108.41, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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

"""US9423599B2/example-1: zoom lens, 8 elements, 1 to 1.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 151.087
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d8, d16, d18; F/4 is assumed, no result depends on it
    1: (1.0, 4.0, 1.549, 0.08, 1.495, -0.000948),
    2: (1.28, 4.0, 0.816, 0.148, 1.694, -0.002859),
    3: (1.5, 4.0, 0.434, 0.216, 1.823, -0.001773),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (1.06332, 3.54561e-01, 6.86894e-02, -3.01529e-01, 1.5646e-01, -1.76066e-01, 2.62163e-01, -1.63045e-01, 2.27693e-01, -3.68179e-01, 2.757e-01, -7.82331e-02, -1.00532e-02, 8.84619e-03),
    2: (8.15026, 3.6683e-01, -6.70658e-02, 4.5777e-01, -2.21829e+00, 4.87527e+00, -5.98302e+00, 3.20363e+00, 5.95662e-01, -6.12832e-01, -1.67411e+00, 2.49287e+00, -1.5417e+00, 4.1166e-01),
}  # fmt: skip


def rows(d4, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2.312, 0.213, (1.491, 57.58)),  # 1: stop
        (-3.458, 0.362, None),
        (-7.513, 0.073, (1.4875, 70.23)),
        (1.173, d4, None),
        (5.84, 0.19, (1.834, 37.16)),  # 5
        (-5.738, 1.146, None),
        (1.428, 0.538, (1.623, 58.16)),
        (-2.334, d8, None),
        (-1.89, 0.2, (1.7847, 25.68)),
        (1.263, 0.084, None),  # 10
        (5.783, 0.144, (1.7725, 49.6)),
        (-1.419, 0.031, None),
        (-0.911, 0.051, (1.5174, 52.43)),
        (-4.543, 0.107, None),
        (9.5, 0.155, (1.788, 47.37)),  # 15
        (-1.474, d16, None),
        (0.0, 0.045, (1.4875, 70.23)),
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
    sm.gaps[0].thi = OBJECT_DISTANCE
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

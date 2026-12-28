"""US9122045B2/example-1: zoom lens, 15 elements, 1 to 1.7 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d16, d25, d29; F/4 is assumed, no result depends on it
    1: (1.0, 1.6, 1.027, 1.172, 0.205, 0.162, 0.018, -0.00551),
    2: (1.37, 4.0, 0.416, 0.95, 0.137, 0.723, 0.355, -0.007979),
    3: (1.7, 4.0, 0.165, 0.447, 0.297, 1.117, 0.554, -0.010427),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (-2.46131, 3.087e-02, 8.0117e-01, -2.09194e+00, 2.5139e+00, -1.35907e+00, -1.2616e-01, 6.4962e-01, -4.8845e-01, 1.8541e-01, 2.9208e-01, -5.8248e-01, 3.7593e-01, -8.409e-02),
    2: (-69.22073, -4.7466e-01, 7.0697e-01, 2.1811e+00, -8.45358e+00, 1.13335e+01, -5.17836e+00, -2.57573e+00, 2.42572e+00, 3.9755e-01, 1.91557e+00, -4.74575e+00, 3.20931e+00, -7.3215e-01),
}  # fmt: skip


def rows(d6, d11, d14, d16, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2.73, 0.175, (1.491, 57.58)),  # 1: stop
        (-2.589, 0.054, None),
        (2.505, 0.1, (1.6204, 60.29)),
        (1.172, 0.526, None),
        (-1.915, 0.066, (1.497, 81.61)),  # 5
        (3.935, d6, None),
        (4.374, 0.222, (1.8061, 33.27)),
        (-7.812, 0.007, None),
        (3.256, 0.349, (1.834, 37.16)),
        (-2.725, 0.062, (1.8467, 23.78)),  # 10
        (21.7, d11, None),
        (-2.395, 0.057, (1.5955, 39.24)),
        (2.314, 0.282, (1.6968, 55.53)),
        (-2.532, d14, None),
        (2.063, 0.146, (1.7015, 41.24)),  # 15
        (10.425, d16, None),
        (-2.378, 0.115, (1.7174, 29.52)),
        (1.499, 0.085, None),
        (-19.407, 0.115, (1.7725, 49.6)),
        (-2.023, 0.068, None),  # 20
        (-0.93, 0.105, (1.6541, 39.68)),
        (2.226, 0.357, (1.618, 63.33)),
        (-1.364, 0.201, None),
        (7.142, 0.193, (1.7859, 44.2)),
        (-3.143, d25, None),  # 25
        (2.269, 0.267, (1.497, 81.61)),
        (-3.972, 0.648, None),
        (0.0, 1.034, (1.5163, 64.14)),
        (0.0, d29, None),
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

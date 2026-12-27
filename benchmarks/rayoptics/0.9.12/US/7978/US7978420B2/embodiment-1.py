"""US7978420B2/embodiment-1: zoom lens, 6 elements, 4.37 to 20.57 mm, f/2.46 to 6.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12, d17
    1: (4.37, 2.46, 15.096, 4.441, 1.966, 0.02638),
    2: (9.51, 3.63, 5.305, 10.273, 1.599, 0.023348),
    3: (20.57, 6.08, 0.547, 21.729, 1.636, 0.026774),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.4587, -5.1726e-05, 4.666e-06, -1.5055e-07, 1.1104e-09),
    2: (-0.528, -6.705e-04, 5.7858e-05, -1.6307e-06, 6.9904e-09),
    3: (0.3722, -1.0103e-03, 4.7777e-05, -1.747e-06, 2.2124e-08),
    4: (-4.5358, -6.1371e-04, 3.4761e-05, -1.5027e-06, 2.2902e-08),
    6: (0.34259, -1.4084e-03, -1.0807e-04, -1.3862e-06, -1.2258e-06),
    7: (28.708, -4.3244e-04, -1.9578e-05, -6.6201e-06, -4.426e-07),
    10: (0.86262, 1.4897e-03, 5.393e-05, 0.0, 0.0),
    11: (0.0, -3.2626e-04, 2.3407e-05, -9.2323e-07, 1.3987e-08),
}  # fmt: skip


def rows(d4, d10, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.0, 0.8, (1.85135, 40.1)),  # 1
        (5.108, 1.739, None),
        (8.5376, 1.862, (2.00178, 19.3)),
        (15.0429, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.929, 1.7, (1.62263, 58.16)),
        (-27.333, 0.1, None),
        (17.071, 1.6, (1.83481, 42.72)),
        (-5.187, 0.4, (1.68893, 31.16)),
        (4.413, d10, None),  # 10
        (24.193, 1.55, (1.76802, 49.24)),
        (-26.664, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.56883, 56.04)),  # 15
        (0.0, 0.6, None),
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

"""USRE39899E/example-5: zoom lens, 9 elements, 3.538 to 10.193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d9, d10, d15, d17; F/4 is assumed, no result depends on it
    1: (3.538, 4.0, 0.49, 5.6, 3.2, 1.45, 3.521262),
    2: (6.063, 4.0, 3.25, 2.83, 2.06, 1.97, 4.135785),
    3: (10.193, 4.0, 5.27, 0.84, 0.6, 2.55, 5.018688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -9.99655e-04, 3.8611e-05, -1.20035e-05, 6.80269e-07),
    11: (-0.218, -6.82101e-04, -1.21088e-05, 3.20658e-06, 2.47777e-07),
    16: (0.0, -9.45299e-04, 2.832288e-05, -2.5004e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d10, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.7, 0.75, (1.80518, 25.42)),  # 1
        (8.376, 0.22, None),
        (8.983, 3.12, (1.6968, 55.53)),
        (1994.627, d4, None),
        (272.962, 0.51, (1.7725, 49.6)),  # 5
        (3.607, 1.9, None),
        (-67.501, 0.51, (1.48749, 70.23)),
        (6.854, 1.49, (1.7225, 29.2)),
        (47.648, d9, None),
        (0.0, d10, None),  # 10: stop
        (5.926, 1.93, (1.6691, 55.4)),
        (-19.572, 0.09, None),
        (4.844, 1.64, (1.6779, 55.34)),
        (51.623, 0.45, (1.84666, 23.78)),
        (3.195, d15, None),  # 15
        (6.105, 1.82, (1.6691, 55.4)),
        (-24.73, d17, None),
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

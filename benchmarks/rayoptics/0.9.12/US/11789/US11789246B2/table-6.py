"""US11789246B2/table-6: zoom lens, 11 elements, 9.38 to 24.48 mm, f/1.86 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d22
    1: (9.38, 1.86, 33.328, 6.395, 2.448, 7.233, 2.496025),
    2: (15.16, 2.34, 17.273, 1.496, 6.207, 10.691, 2.496241),
    3: (24.48, 2.9, 3.918, 1.496, 12.351, 15.061, 2.497232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.488, 1.078e-04, -3.224e-07, 1.13e-09, -1.639e-12),
    4: (0.0, 1.127e-05, 9.434e-09, -3.189e-11, 1.816e-13),
    8: (-1.946, 2.454e-05, 1.313e-08, 0.0, 0.0),
    9: (0.0, 1.85e-05, -1.161e-08, 0.0, 0.0),
    15: (0.0, 1.532e-05, 1.146e-07, -3.308e-10, 1.869e-12),
    17: (0.0, 1.514e-05, -3.425e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.635, 1.904, (1.6935, 53.2)),  # 1
        (12.692, 12.707, None),
        (-43.961, 1.36, (1.5891, 61.2)),
        (94.705, 0.204, None),
        (36.364, 3.4, (2.0007, 25.5)),  # 5
        (137.48, d6, None),
        (0.0, d7, None),  # 7: stop
        (19.25, 4.42, (1.7433, 49.3)),
        (-87.249, 2.324, None),
        (42.229, 2.924, (1.5932, 67.9)),  # 10
        (-42.229, 0.952, (1.738, 32.3)),
        (16.308, 3.907, None),
        (28.541, 0.952, (1.7283, 28.4)),
        (19.153, 4.624, (1.4971, 81.5)),
        (-24.109, d15, None),  # 15
        (378.265, 1.088, (1.7433, 49.3)),
        (32.168, d17, None),
        (39.13, 4.216, (1.8348, 42.7)),
        (-74.718, 1.224, (1.6889, 31.2)),
        (-262.292, 5.937, None),  # 20
        (0.0, 2.123, (1.5168, 63.9)),
        (0.0, d22, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

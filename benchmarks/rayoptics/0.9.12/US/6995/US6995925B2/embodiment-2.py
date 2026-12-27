"""US6995925B2/embodiment-2: zoom lens, 5 elements, 5.18 to 14.4 mm, f/3.31 to 4.73. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10
    1: (5.18, 3.31, 26.01, 0.0),
    2: (14.4, 4.73, 3.67, 9.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.33, 4.221e-05, -5.674e-07, 2.4e-09),
    2: (-1.29, 8.977e-04, 1.153e-06, 0.0),
    6: (0.2, -1.132e-04, -7.875e-07, -2.9e-08),
    7: (-3.9, 5.822e-04, 3.645e-06, 2.8e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.26, (1.51055, 56.3)),  # 1
        (4.514, 4.33, None),
        (9.199, 2.2, (1.7343, 28.3)),
        (13.48, d4, None),
        (0.0, 1.08, None),  # 5: stop
        (6.714, 2.7, (1.51055, 56.3)),
        (-75.055, 1.54, None),
        (0.0, 1.04, (1.83932, 37.1)),
        (5.8, 3.02, (1.48914, 70.4)),
        (-8.946, d10, None),  # 10
        (0.0, 1.75, (1.51872, 64.2)),
        (0.0, 12.45, None),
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

"""US10031322B2/example-6: zoom lens, 6 elements, 5.38 to 13.45 mm, f/3.04 to 4.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d7, d11, d13, d15
    1: (5.38001, 3.0358, 11.53527, 2.10162, 3.9682, 1.75491),
    2: (8.50001, 3.8702, 6.1529, 2.49863, 9.09478, 1.61369),
    3: (13.45001, 4.5606, 0.5, 3.6843, 10.56416, 4.61155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.6048e-04, -3.2365e-06, 2.2913e-08, 0.0),
    9: (0.0, -3.0615e-04, -2.033e-06, -1.0403e-07, 0.0),
    13: (-3.5241, 1.8328e-03, -1.6164e-05, 3.5495e-06, -1.241e-07),
}  # fmt: skip


def rows(d7, d11, d13, d15):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.3427, 2.0, (1.84666, 23.78)),  # 1
        (-115.4656, 0.4, None),
        (-52.5304, 1.0, (1.6935, 53.21)),
        (5.8428, 1.8, None),
        (0.0, 4.0, (1.56883, 56.36)),  # 5
        (0.0, 3.8, (1.56883, 56.36)),
        (0.0, d7, None),
        (0.0, 0.6, None),  # 8: stop
        (8.0295, 2.8, (1.6935, 53.21)),
        (-5.9145, 0.8, (1.8044, 39.59)),  # 10
        (-12.364, d11, None),
        (26.8805, 0.8, (1.84666, 23.78)),
        (7.1849, d13, None),
        (10.7803, 3.1, (1.48749, 70.23)),
        (-52.9481, d15, None),  # 15
        (0.0, 1.5, (1.51633, 64.14)),
        (0.0, 1.44, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 20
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

"""US8649107B2/embodiment-4: zoom lens, 7 elements, 18.54 to 34.92 mm, f/4.06 to 5.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d11, d13
    1: (18.54, 4.06, 16.676, 4.332, 2.972),
    2: (26.99, 4.88, 7.013, 4.428, 8.663),
    3: (34.92, 5.65, 2.2, 4.501, 14.019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.32893e-06, -2.24458e-08, 1.93285e-10, -3.44752e-13),
    2: (-0.79419, 3.30162e-05, 7.76097e-08, -2.39035e-10, 5.45533e-12),
    6: (0.0, -4.90289e-05, -2.12834e-06, 1.14436e-07, -2.83441e-09),
    7: (0.0, 7.50664e-05, -2.41299e-06, 1.64349e-07, -4.00687e-09),
    12: (0.0, -1.3304e-04, -9.95477e-07, -1.21652e-08, -1.47053e-10),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.658, 1.0, (1.85135, 40.1038)),  # 1
        (12.581, 3.647, None),
        (17.019, 1.713, (1.92286, 20.88)),
        (27.24, d4, None),
        (0.0, 0.6, None),  # 5: stop
        (11.19, 2.026, (1.61881, 63.8544)),
        (-41.284, 2.872, None),
        (-40.853, 0.8, (1.74077, 27.76)),
        (14.437, 1.863, None),
        (22.414, 3.136, (1.63854, 55.4487)),  # 10
        (-13.414, d11, None),
        (-12.7, 1.0, (1.7433, 49.2208)),
        (-173.166, d13, None),
        (-21723.8, 1.863, (1.80518, 25.4559)),
        (-75.773, 12.5, None),  # 15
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

"""US8649107B2/embodiment-2: zoom lens, 8 elements, 18.52 to 34.9 mm, f/4.09 to 6.01. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d11, d13
    1: (18.52, 4.09, 16.539, 7.367, 0.979),
    2: (24.97, 4.86, 8.792, 7.482, 5.698),
    3: (34.9, 6.01, 2.2, 7.747, 12.483),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.79419, 2.68223e-05, 2.16021e-07, -1.50337e-09, 9.60158e-12),
    7: (0.0, -1.71698e-05, -5.56617e-07, -1.57147e-09, 1.09108e-10),
    8: (0.0, 8.64552e-05, -1.24727e-06, 7.75912e-08, -1.70809e-09),
    12: (0.0, -2.46673e-04, -3.20591e-06, -4.83094e-09, -2.21635e-09),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.607, 1.0, (1.883, 40.8047)),  # 1
        (15.545, 0.1, (1.517, 49.9592)),
        (14.244, 4.497, None),
        (20.035, 1.517, (1.92286, 20.88)),
        (30.793, d5, None),  # 5
        (0.0, 0.6, None),  # 6: stop
        (10.928, 3.0, (1.61881, 63.8544)),
        (104.292, 0.5, None),
        (-118.496, 2.8, (1.83481, 42.72)),
        (-8.923, 1.4, (1.74077, 27.76)),  # 10
        (-55.095, d11, None),
        (-13.5, 1.2, (1.744, 44.7192)),
        (-173.166, d13, None),
        (-21723.8, 3.0, (1.7433, 49.2208)),
        (-36.816, 12.5, None),  # 15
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

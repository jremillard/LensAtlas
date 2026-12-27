"""US9519125B2/embodiment-3: zoom lens, 9 elements, 4.45 to 47.85 mm, f/3.29 to 6.67. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (4.45, 3.29, 0.74, 14.1, 3.53, 3.79),
    2: (15.78, 5.42, 8.85, 5.37, 12.01, 2.96),
    3: (47.85, 6.67, 18.28, 0.51, 16.3, 2.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (16.59665, -1.65337e-03, 8.28415e-05, -2.38282e-06, 3.63792e-08),
    7: (1.34197, -2.13193e-03, 1.04651e-04, -4.07091e-06, 6.34056e-08),
    10: (-0.71367, -4.46683e-04, 5.25959e-05, -6.55779e-06, 0.0),
    11: (-8.27349, 5.75821e-05, 8.99935e-05, -1.56248e-05, 5.71005e-07),
    15: (-2.51515, 1.11192e-03, -1.30108e-04, 6.01649e-06, -1.0344e-07),
    16: (-0.29582, 1.56741e-03, -1.75935e-04, 7.48039e-06, -1.19345e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.289, 0.68, (2.001, 29.13)),  # 1: stop
        (12.012, 3.33, (1.6968, 55.46)),
        (375.954, d3, None),
        (-76.08, 0.5, (1.8061, 40.73)),
        (5.392, 1.88, None),  # 5
        (19.818, 0.7, (1.5312, 56.51)),
        (8.04, 0.1, None),
        (7.321, 1.42, (2.1042, 17.02)),
        (10.82, d9, None),
        (4.838, 1.98, (1.5892, 60.62)),  # 10
        (-12.275, 0.12, None),
        (7.348, 1.12, (1.8061, 33.27)),
        (-147.73, 0.36, (1.8052, 25.46)),
        (3.542, d14, None),
        (34.501, 1.7, (1.5312, 56.51)),  # 15
        (-13.948, d16, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.53, None),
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

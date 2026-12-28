"""US7982966B2/example-2: zoom lens, 12 elements, 4.76 to 16.83 mm, f/3.43 to 5.32. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28
    1: (4.76, 3.43, 1.2174, 7.8909, 6.9417, 5.709, 0.602425),
    2: (10.895, 4.38, 6.282, 2.8265, 3.3531, 9.2974, 0.601956),
    3: (16.8301, 5.32, 8.0585, 1.05, 1.1, 11.5506, 0.601675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-4.8785, 4.8309e-05, -8.3247e-07, 1.715e-09, 4.4539e-11),
    10: (-10.0, 1.3364e-03, -5.0474e-05, 1.5973e-06, 1.2041e-08),
    14: (-0.555, 1.9519e-04, 1.4324e-05, 1.3179e-06, -6.5285e-09),
    21: (-0.7548, 3.9638e-04, 1.243e-07, 4.3306e-07, -2.1186e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.7424, 0.8, (1.94594, 17.98)),  # 1
        (9.3864, 1.95, None),
        (21.6083, 0.8, (1.94594, 17.98)),
        (12.2621, 1.95, None),
        (0.0, 10.0, (1.883, 40.76)),  # 5
        (0.0, 0.3, None),
        (16.8349, 2.6, (1.77377, 47.17)),
        (-17.3291, d8, None),
        (-30.3831, 0.8, (1.85135, 40.1)),
        (9.5012, 1.0, None),  # 10
        (-33.3537, 0.8, (1.816, 46.62)),
        (7.2272, 1.38, (1.94594, 17.98)),
        (51.7364, d13, None),
        (6.1623, 1.46, (1.58913, 61.25)),
        (-32.7052, 0.5, None),  # 15
        (0.0, 0.5, None),  # 16: stop
        (16.2574, 1.85, (1.6516, 58.55)),
        (-3.7749, 0.8, (1.83481, 42.71)),
        (9.8126, d19, None),
        (11.0508, 2.15, (1.60602, 57.44)),  # 20
        (-11.7394, 0.2, None),
        (6.0262, 2.05, (1.497, 81.54)),
        (24.0461, 0.8, (1.92286, 20.88)),
        (5.4797, d24, None),
        (0.0, 0.55, (1.54437, 70.51)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d28, None),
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

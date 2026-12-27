"""US9448418B2/example-3: zoom lens, 13 elements, 16.49 to 48.58 mm, f/3.63 to 5.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d22, d26
    1: (16.49, 3.63, 0.7, 14.14, 2.2, 2.455494),
    2: (27.99, 4.61, 9.36, 7.72, 12.81, 2.453962),
    3: (48.58, 5.81, 21.88, 3.49, 24.9, 2.439051),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, -1.4765855e-04, -4.8625792e-04, 1.3167844e-04, -1.4177767e-05, 1.0353715e-07, 5.6316752e-08, 2.5791702e-09, -1.554552e-10, -2.7284805e-11, -2.0597181e-12, -1.0293307e-14, 4.9582884e-15, 3.0618207e-16, 3.3012078e-17, -1.1883153e-17, 5.0695607e-18, 5.1472711e-19, -7.9425527e-20),
    7: (0.0, -5.464103e-04, -2.3461534e-04, 5.5223344e-05, -1.4244118e-06, -7.612251e-07, 5.4180143e-09, 8.7801675e-09, 7.1755496e-10, -2.109498e-11, -1.1627035e-11, -1.3520454e-12, -3.1622439e-14, 1.0764336e-14, 2.0690619e-15, 1.4287425e-16, -1.0531626e-17, -2.6774878e-18, 1.0075228e-19),
    11: (0.0, 1.0852813e-05, -7.4855809e-05, 3.9599921e-05, -8.9390256e-06, -1.8348813e-06, 9.3341107e-07, -1.0053916e-07, 2.774161e-09, -9.9974413e-10, -5.4893535e-12, 2.5392007e-11, 2.4234326e-12, -5.2758878e-13, -8.351113e-14, -8.4534949e-15, 2.774994e-15, 1.0294153e-15, -1.2938586e-16),
    12: (0.0, 1.3354157e-05, 9.3838025e-05, -5.4418771e-05, 2.7739702e-05, -5.866779e-06, 2.6426678e-07, -7.885386e-09, 1.9662739e-08, -3.4216618e-10, -5.022821e-10, -7.3437667e-11, 7.0204465e-12, 6.010011e-12, -8.1353849e-13, -1.7966048e-14, -9.4865726e-16, 1.4608591e-15, -5.4064725e-17),
    16: (0.0, -1.8475321e-04, 2.2412869e-04, -2.9386889e-05, 1.8983059e-06, 4.4876342e-07, 1.1931679e-08, -1.0807183e-08, -2.5215812e-09, -2.030039e-10, 3.8318033e-11, 1.7704485e-11, 3.5823309e-12, 3.4592999e-13, -4.1162058e-14, -2.7781574e-14, -6.8630813e-15, -6.1332048e-16, 3.444454e-16),
    17: (0.0, -2.7104807e-05, 1.6384072e-04, -1.481361e-05, 7.723537e-07, 2.3347243e-09, 1.5866531e-08, 4.3548581e-09, 5.0456663e-10, -3.8430193e-11, -3.2341222e-11, -8.3678858e-12, -1.3123551e-12, -6.730541e-14, 3.3626761e-14, 1.4645816e-14, 3.1878332e-15, 2.1003518e-16, -1.5985069e-16),
}  # fmt: skip


def rows(d3, d9, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.6209, 1.36, (1.92286, 18.9)),  # 1
        (34.9993, 5.2, (1.83481, 42.73)),
        (160.4833, d3, None),
        (44.9993, 1.0, (1.883, 40.76)),
        (10.03, 5.8, None),  # 5
        (-100.232, 1.05, (1.58313, 59.46)),
        (21.3441, 0.14, None),
        (16.8926, 2.5, (1.94595, 17.98)),
        (36.4909, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (18.6899, 2.45, (1.80348, 40.44)),
        (-2970.5634, 1.89, None),
        (-214748.3648, 0.71, (1.82, 27.9)),
        (15.1326, 4.01, (1.497, 81.54)),
        (-12.6541, 2.2, None),  # 15
        (-57.223, 1.0, (1.58313, 59.46)),
        (37.9995, 4.47, None),
        (38.7071, 2.8, (1.70904, 56.05)),
        (-34.3705, 3.8, None),
        (-20.4469, 0.81, (1.71345, 39.36)),  # 20
        (23.37, 3.1, (1.6321, 37.04)),
        (-101.5658, d22, None),
        (-3297.4418, 2.4, (1.82001, 46)),
        (-77.6992, 11.83, None),
        (0.0, 2.85, (1.54763, 54.98)),  # 25
        (0.0, d26, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

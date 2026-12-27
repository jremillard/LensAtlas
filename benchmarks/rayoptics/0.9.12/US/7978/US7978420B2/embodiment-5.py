"""US7978420B2/embodiment-5: zoom lens, 5 elements, 4.37 to 17.5 mm, f/2.42 to 5.46. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d11, d16
    1: (4.37, 2.42, 15.012, 3.829, 2.254, 0.025084),
    2: (8.75, 3.49, 6.362, 9.399, 1.769, 0.012502),
    3: (17.5, 5.46, 1.5, 18.991, 1.945, 0.012383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (10.24, -4.92e-05, 2.1891e-06, -1.6397e-07, 1.6125e-09),
    2: (-0.30385, -9.64e-04, 5.8364e-05, -1.8936e-06, -4.4796e-09),
    3: (0.01254, -1.3033e-03, 5.8469e-05, -1.7293e-06, 2.1331e-08),
    4: (-17.061, -7.5263e-04, 3.9884e-05, -1.6551e-06, 2.8336e-08),
    6: (-0.43956, -8.5258e-05, -6.4319e-06, 0.0, 0.0),
    7: (-34.326, 3.7531e-05, -1.2747e-06, 0.0, 0.0),
    9: (0.91029, -1.6236e-04, 4.7102e-05, 0.0, 0.0),
    10: (0.0, -4.522e-04, 3.1656e-05, -1.3471e-06, 2.2038e-08),
}  # fmt: skip


def rows(d4, d9, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.54, 0.8, (1.85135, 40.1)),  # 1
        (5.103, 1.746, None),
        (9.279, 1.654, (2.00178, 19.3)),
        (16.7998, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.074, 1.7, (1.59201, 67.02)),
        (-17.247, 0.987, None),
        (9.735, 0.407, (1.82114, 24.06)),
        (4.025, d9, None),
        (21.957, 1.65, (1.76802, 49.24)),  # 10
        (-22.241, d11, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.56883, 56.04)),
        (0.0, 0.6, None),  # 15
        (0.0, d16, None),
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

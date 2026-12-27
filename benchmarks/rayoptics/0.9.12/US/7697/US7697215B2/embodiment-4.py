"""US7697215B2/embodiment-4: zoom lens, 7 elements, 5.95 to 17.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16; F/4 is assumed, no result depends on it
    1: (5.95, 4.0, 13.752, 4.436, 3.519, 1.122826),
    2: (10.03, 4.0, 6.381, 10.126, 2.635, 1.119103),
    3: (17.35, 4.0, 1.498, 18.382, 1.847, 1.09834),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.568539, -2.209e-05, 1.75179e-06, -1.4048e-07, 1.50825e-09),
    6: (-0.461647, 7.53395e-05, -2.09075e-06, 7.1789e-07, -2.38277e-08),
    13: (0.0, -1.87866e-04, 2.07145e-05, -1.30562e-06, 3.21645e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.743, 1.22, (1.75016, 45.05)),  # 1
        (4.896, 1.7, None),
        (8.112, 1.35, (1.84666, 23.78)),
        (16.474, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (5.075, 1.25, (1.80431, 40.87)),
        (15.0, 0.3, None),
        (8.701, 1.0, (1.72916, 54.66)),
        (21.624, 0.4, (1.84666, 23.78)),
        (4.08, 0.5, None),  # 10
        (17.789, 1.2, (1.7725, 49.65)),
        (-27.903, d12, None),
        (16.588, 1.45, (1.66547, 55.18)),
        (-94.091, d14, None),
        (0.0, 1.8, (1.5168, 64.2)),  # 15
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

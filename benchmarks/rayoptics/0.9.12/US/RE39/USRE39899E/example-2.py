"""USRE39899E/example-2: zoom lens, 9 elements, 2.924 to 8.425 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d16, d18; F/4 is assumed, no result depends on it
    1: (2.924, 4.0, 0.36, 4.46, 2.85, 1.02, 2.688644),
    2: (5.049, 4.0, 2.53, 2.29, 1.7, 1.85, 3.003357),
    3: (8.425, 4.0, 4.14, 0.69, 0.5, 1.88, 4.179174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.218, -4.7909e-03, 7.18792e-04, -2.84416e-04, 4.21243e-05),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (9.603, 0.64, (1.84666, 23.78)),  # 1
        (6.804, 2.74, (1.60311, 60.64)),
        (121.247, d3, None),
        (21.867, 0.41, (1.6516, 58.55)),
        (2.74, 1.87, None),  # 5
        (-17.627, 0.37, (1.56384, 60.67)),
        (10.992, -0.01, None),
        (4.352, 0.93, (1.80518, 25.42)),
        (6.985, d9, None),
        (0.0, d10, None),  # 10: stop
        (6.533, 1.96, (1.6779, 55.34)),
        (-6.275, 0.45, None),
        (6.079, 1.25, (1.60311, 60.64)),
        (-9.868, 0.07, None),
        (25.676, 0.37, (1.84666, 23.78)),  # 15
        (2.938, d16, None),
        (7.544, 0.91, (1.58913, 61.14)),
        (-46.01, d18, None),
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

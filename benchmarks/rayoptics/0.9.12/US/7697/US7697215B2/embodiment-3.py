"""US7697215B2/embodiment-3: zoom lens, 7 elements, 5.95 to 17.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16; F/4 is assumed, no result depends on it
    1: (5.95, 4.0, 13.936, 4.456, 3.653, 1.12312),
    2: (10.04, 4.0, 5.938, 9.702, 3.175, 1.126495),
    3: (17.35, 4.0, 1.417, 18.884, 1.523, 1.111465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.58025, -6.08937e-05, 2.71922e-06, -2.04421e-07, 2.41794e-09),
    6: (-0.459131, 8.20384e-05, -1.42292e-06, 7.67524e-07, -2.13672e-08),
    13: (0.0, -1.88297e-04, 2.18481e-05, -1.33504e-06, 3.12118e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.644, 1.35, (1.75016, 45.05)),  # 1
        (4.924, 1.7, None),
        (8.464, 1.35, (1.84666, 23.78)),
        (18.924, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (5.113, 1.25, (1.80431, 40.87)),
        (9.677, 0.3, None),
        (7.409, 1.0, (1.72916, 54.66)),
        (19.573, 0.5, (1.84666, 23.78)),
        (4.303, 0.5, None),  # 10
        (18.981, 0.8, (1.7725, 49.65)),
        (-20.696, d12, None),
        (14.734, 1.45, (1.66547, 55.18)),
        (0.0, d14, None),
        (0.0, 2.04, (1.5168, 64.2)),  # 15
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

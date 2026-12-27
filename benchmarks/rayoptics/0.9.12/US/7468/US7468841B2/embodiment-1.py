"""US7468841B2/embodiment-1: zoom lens, 8 elements, 5.5 to 15.4 mm, f/2.84 to 4.03. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d5, d11, d15
    1: (5.5, 2.84, 22.771, 1.914, 2.94),
    2: (7.72, 3.11, 13.469, 2.163, 5.066),
    3: (15.4, 4.03, 1.941, 3.348, 11.624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.20866e-04, -2.49428e-06, 2.30481e-08, -2.3179e-10),
    10: (0.0, -1.05604e-04, -4.49991e-06, 1.72248e-07, -1.05206e-08),
    14: (0.0, -1.42896e-04, 3.23388e-07, -3.46717e-08, 8.34113e-10),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.812, 0.55, (1.8061, 40.7)),  # 1
        (7.738, 3.752, None),
        (241.733, 1.274, (1.7433, 49.2)),
        (10.925, 2.243, (1.80518, 25.5)),
        (54.912, d5, None),  # 5
        (18.364, 2.217, (1.72916, 54.7)),
        (-14.861, 0.45, (1.90366, 29.5)),
        (-36.692, 1.0, None),
        (0.0, 1.716, None),  # 9: stop
        (6.41, 1.449, (1.58913, 61.3)),  # 10
        (20.266, d11, None),
        (11.379, 0.555, (1.80518, 25.5)),
        (4.729, 6.013, None),
        (8.829, 1.657, (1.48749, 70.4)),
        (-97.206, d15, None),  # 15
        (0.0, 2.3, (1.5168, 64.2)),
        (0.0, 0.7, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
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

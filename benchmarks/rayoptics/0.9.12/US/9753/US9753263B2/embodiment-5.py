"""US9753263B2/embodiment-5: zoom lens, 9 elements, 2.94 to 11.4 mm, f/1.27 to 3.14. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d5, d8, d18
    1: (2.94, 1.27, 13.97, 10.9, 1.65),
    2: (11.4, 3.14, 3.41, 0.4, 12.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.02e-05, 6.35e-07, -3e-08, 3.07e-10),
    9: (-0.7914, -2.58e-05, -8.64e-07, 1.58e-08, -4.23e-10),
    10: (0.0, 1.12e-04, -1.38e-06, 3.76e-08, -4.97e-10),
    17: (1.3942, -8.49e-04, -4.95e-05, -1.36e-06, -7.65e-08),
    18: (0.0, 4.04e-05, -2.88e-05, -3.65e-06, 1.48e-07),
}  # fmt: skip


def rows(d5, d8, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.426, 0.85, (1.9537, 32.3188)),  # 1
        (7.04, 5.65, None),
        (-16.0, 0.6, (1.4875, 70.4412)),
        (14.592, 2.21, (2.0017, 19.324)),
        (71.4, d5, None),  # 5
        (0.0, 0.21, (1.518, 74.6)),
        (0.0, 0.0, None),  # 7: stop
        (0.0, d8, None),
        (8.03, 3.36, (1.5533, 71.6846)),
        (-90.12, 0.15, None),  # 10
        (10.539, 3.67, (1.437, 95.1004)),
        (-22.715, 0.15, None),
        (49.937, 1.42, (2.1041, 17.018)),
        (-38.286, 0.7, (2.0006, 25.458)),
        (4.55, 2.37, (1.437, 95.1004)),  # 15
        (21.443, 0.15, None),
        (7.0, 2.51, (1.6889, 31.1605)),
        (17.5, d18, None),
        (0.0, 1.1, (1.523, 58.5876)),
        (0.0, 2.4, None),  # 20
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

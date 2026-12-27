"""US7872808B2/embodiment-2: zoom lens, 9 elements, 5.13 to 32.32 mm, f/2.77 to 5.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18
    1: (5.13, 2.77, 0.66, 21.56, 6.93, 2.47, 1.357216),
    2: (14.66, 3.93, 9.54, 6.38, 11.92, 5.39, 1.381198),
    3: (32.32, 5.66, 18.17, 1.74, 23.85, 6.71, 1.412694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4.20005, 1.4249e-06, -2.00813e-08, 4.45186e-10, -3.30563e-12),
    3: (0.0, 1.89494e-04, -3.47818e-06, 9.55476e-09, -1.0302e-11),
    6: (-0.0901718, -6.19642e-04, 2.5466e-05, -1.20602e-07, -1.77057e-08),
    7: (0.0, -5.0356e-04, 1.11097e-05, 6.13466e-08, -3.96253e-09),
    8: (0.0, -4.52562e-04, 7.86727e-06, -3.30406e-08, -1.92857e-09),
    10: (0.195352, -5.92223e-04, -2.55189e-05, -6.20806e-07, 0.0),
    11: (-47.0195, 1.13523e-04, -1.83237e-05, 5.13481e-07, 0.0),
    15: (-2.41767, 5.46963e-05, -3.80283e-06, 2.22888e-07, -9.22607e-09),
    16: (0.0, -1.00773e-04, -1.77791e-06, 7.88637e-08, -6.45996e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (205.886, 2.42, (1.8352, 53)),  # 1
        (-60.783, d2, None),
        (-125.455, 0.05, (1.63555, 22.7)),
        (2463.893, 0.8, (1.9873, 36.6)),
        (7.449, 0.05, (1.52415, 51.5)),  # 5
        (6.241, 1.98, None),
        (10.936, 1.93, (2.14352, 17.8)),
        (18.946, d8, None),
        (0.0, -0.6, None),  # 9: stop
        (5.541, 1.74, (1.58913, 61.1)),  # 10
        (-30.842, 0.1, None),
        (5.257, 1.03, (1.497, 81.5)),
        (8.588, 0.5, (1.80518, 25.4)),
        (3.611, d14, None),
        (13.105, 1.6, (1.864, 40.6)),  # 15
        (49.433, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d18, None),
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

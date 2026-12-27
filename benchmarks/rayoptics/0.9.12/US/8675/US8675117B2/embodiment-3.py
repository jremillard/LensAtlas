"""US8675117B2/embodiment-3: zoom lens, 10 elements, 4.38 to 51.5 mm, f/3.37 to 5.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19
    1: (4.38, 3.37, 0.35, 12.533, 8.227),
    2: (14.79, 5.05, 11.326, 4.522, 13.816),
    3: (51.5, 5.84, 23.711, 0.2, 16.232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (4.08242, -2.71576e-04, -3.42741e-06, -1.57971e-07, 3.09566e-09),
    7: (-0.338986, 3.88422e-04, 4.62718e-05, 5.80287e-07, -9.3021e-08),
    11: (-238.67, 7.38773e-05, -1.98687e-05, 1.06844e-06, -2.42865e-08),
    13: (0.0, -9.21344e-04, -2.68616e-04, 5.28875e-05, -1.22228e-05),
    14: (0.0, -1.68597e-03, -1.39654e-04, -2.85308e-05, -3.38493e-06),
    18: (-20.8653, -3.12947e-03, -3.31468e-04, -3.96799e-04, 3.76249e-05),
    19: (-2023.91, -1.19303e-06, -3.70664e-04, -1.45787e-04, 1.12636e-05),
}  # fmt: skip


def rows(d5, d11, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.91, 0.6, (1.84666, 23.78)),  # 1
        (30.76, 2.692, (1.59282, 68.624)),
        (-168.93, 0.15, None),
        (26.0, 1.889, (1.7725, 49.624)),
        (58.03, d5, None),  # 5
        (18.0, 0.5, (1.8802, 37.22)),
        (4.59, 2.599, None),
        (-24.61, 0.4, (1.7725, 49.624)),
        (10.24, 0.35, None),
        (10.0, 1.297, (2.0017, 19.324)),  # 10
        (43.38, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (4.2, 1.6, (1.58913, 61.251)),
        (-80.0, 0.206, None),
        (47.81, 1.5, (1.497, 81.608)),  # 15
        (-12.34, 0.6, (1.74077, 27.761)),
        (8.6, 0.3, None),
        (9.31, 0.817, (1.61881, 63.855)),
        (55.19, d19, None),
        (0.0, 0.1, (1.5168, 64.2)),  # 20
        (0.0, 0.1, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.5, None),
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

"""US11294156B2/embodiment-3: zoom lens, 27 elements, 4.43 to 60.25 mm, f/1.86 to 2.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36

POSITIONS = {  # focal length, F-number, d21, d30, d33, d35
    1: (4.43, 1.86, 0.65, 40.88, 14.36, 8.35),
    2: (16.45, 1.86, 37.09, 4.91, 17.47, 4.77),
    3: (60.25, 2.78, 52.71, 4.4, 2.11, 5.02),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 1.60188e-05, 3.89922e-06, -1.68458e-07, 1.07694e-08, -3.0623e-10, 7.79026e-12, -1.17457e-12, 9.49367e-14, -4.11466e-15, 1.11174e-16, -1.90016e-18, 1.85192e-20, -7.32479e-23, -6.14971e-26),
    3: (0.0, -1.2801e-05, -2.18327e-06, 4.37046e-07, -7.46601e-08, 9.13598e-09, -7.11385e-10, 3.03267e-11, -3.2342e-13, -3.27268e-14, 1.59786e-15, -1.78219e-17, -6.51605e-19, 2.23023e-20, -2.0404e-22),
    10: (0.0, -3.60136e-06, 1.0807e-06, -1.77292e-08, 1.37549e-08, -2.66936e-09, 2.71473e-10, -1.44188e-11, 2.08368e-13, 1.68104e-14, -7.68841e-16, -4.82004e-18, 1.05285e-18, -2.6401e-20, 2.18705e-22),
    34: (-13.2879, 0.0, 1.73777e-06, 0.0, -4.65336e-09, 0.0, 2.82343e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d35):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1918.222, 2.5, (1.83481, 42.7)),  # 1
        (30.936, 17.09, None),
        (159.855, 2.0, (1.83481, 42.7)),
        (86.331, 10.04, None),
        (-94.827, 1.8, (1.83481, 42.7)),  # 5
        (-527.011, 0.15, None),
        (94.27, 4.26, (1.92286, 18.9)),
        (347.768, 1.67, None),
        (164.79, 8.26, (1.603, 65.4)),
        (-99.054, 4.41, None),  # 10
        (-604.301, 8.0, (1.43387, 95.1)),
        (-55.085, 0.3, None),
        (-53.196, 1.7, (1.8, 29.8)),
        (-110.385, 0.18, None),
        (169.977, 1.7, (1.9165, 31.6)),  # 15
        (53.615, 13.56, (1.43875, 94.7)),
        (-122.22, 0.4, None),
        (861.296, 9.06, (1.43387, 95.1)),
        (-67.47, 0.4, None),
        (111.203, 8.23, (1.76385, 48.5)),  # 20
        (-166.639, d21, None),
        (96.566, 0.7, (2.001, 29.1)),
        (17.507, 4.07, None),
        (-61.457, 0.7, (1.43875, 94.7)),
        (70.548, 2.33, None),  # 25
        (-109.228, 5.39, (1.85478, 24.8)),
        (-14.852, 0.7, (1.883, 40.8)),
        (171.286, 0.21, None),
        (40.389, 3.04, (1.64769, 33.8)),
        (-122.593, d30, None),  # 30
        (-32.417, 0.8, (1.72916, 54.7)),
        (45.308, 2.57, (1.84666, 23.8)),
        (1466.077, d33, None),
        (66.039, 6.29, (1.58913, 61.1)),
        (-54.493, d35, None),  # 35
        (0.0, 1.84, None),  # 36: stop
        (122.97, 5.35, (1.51742, 52.4)),
        (-46.108, 1.0, (1.83481, 42.7)),
        (-164.538, 35.5, None),
        (61.903, 5.47, (1.6398, 34.5)),  # 40
        (-51.062, 1.55, None),
        (-91.972, 0.9, (1.883, 40.8)),
        (27.882, 5.27, (1.48749, 70.2)),
        (-141.929, 0.2, None),
        (61.77, 7.82, (1.43875, 94.7)),  # 45
        (-21.051, 0.9, (2.001, 29.1)),
        (-54.423, 0.13, None),
        (141.825, 5.35, (1.48749, 70.2)),
        (-31.912, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 7.45, None),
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
print(json.dumps(out))

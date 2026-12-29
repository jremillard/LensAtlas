"""US6122111A/table-1: zoom lens, 23 elements, 15.3 to 49.2 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, d9, d19, d38
    1: (15.3, 2.2, 0.109, 81.386, 0.1),
    2: (23.9, 2.2, 27.982, 26.018, 27.592),
    3: (42.5, 2.2, 9.423, 3.205, 68.959),
    4: (49.2, 2.2, 0.1, 0.971, 80.521),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    2: (-1.5066, 2.0962e-06, -7.9395e-10, 6.1324e-13, -2.8537e-16, 3.1072e-20),
    43: (-2.2286, 2.2871e-06, -2.1575e-09, 9.2167e-12, -1.2856e-14, 0.0),
}


def rows(d9, d19, d38):
    """Radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (218.818, 5.0, (1.438, 95)),  # 1
        (38.506, 23.534, None),
        (222.116, 3.8, (1.6179999999999999, 63.4)),
        (43.328, 5.3, None),
        (51.336, 15.592, (1.805177, 25.435012)),  # 5
        (77.033, 0.1, None),
        (43.19, 7.697, (1.438, 95)),
        (55.573, 4.431, None),
        (0.0, d9, None),
        (129.546, 5.181, (1.636358, 35.376536)),  # 10
        (-318.127, 2.2, (1.804398, 39.581254)),
        (97.742, 3.871, None),
        (-515.815, 2.17, (1.762001, 40.100947)),
        (86.505, 0.7, None),
        (44.464, 3.56, (1.846658, 23.885544)),  # 15
        (56.665, 2.0, (1.806098, 40.948508)),
        (38.814, 1.38, None),
        (47.058, 3.799, (1.805177, 25.435012)),
        (70.812, d19, None),
        (73.576, 5.284, (1.617999, 63.386441)),  # 20
        (-467.06, 1.3, None),
        (0.0, 1.32, None),  # 22: stop
        (64.719, 4.599, (1.617999, 63.386441)),
        (280.545, 6.476, None),
        (-44.031, 2.15, (1.804, 46.575911)),  # 25
        (-276.492, 0.1, None),
        (104.569, 11.912, (1.43875, 94.960437)),
        (-45.864, 0.1, None),
        (-125.907, 2.2, (1.733997, 51.488026)),
        (63.152, 4.979, None),  # 30
        (14624, 2.25, (1.720467, 34.716156)),
        (84.356, 9.972, (1.603001, 65.479908)),
        (-87.065, 0.1, None),
        (88.905, 2.55, (1.521, 52.6)),
        (56.43, 14.288, (1.43875, 94.960437)),  # 35
        (-114.09, 0.1, None),
        (84.019, 6.824, (1.720002, 46.035166)),
        (391.268, d38, None),
        (0.0, 0.6, None),
        (1395.656, 2.527, (1.784718, 25.712726)),  # 40
        (-105.898, 0.1, None),
        (-220.862, 1.8, (1.901355, 31.550244)),
        (72.073, 0.911, None),
        (128.877, 3.169, (1.720002, 46.035166)),
        (-118.373, 53.3, None),  # 45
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

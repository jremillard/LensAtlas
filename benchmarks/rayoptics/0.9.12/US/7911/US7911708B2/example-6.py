"""US7911708B2/example-6: zoom lens, 10 elements, 5.2 to 35 mm, f/2.9 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.2, 2.9, 0.83822, 8.49164, 3.33154, 1.98878),
    2: (15.0, 4.2, 12.69829, 2.26178, 1.73374, 9.21679),
    3: (35.0, 5.8, 23.53397, 0.68535, 12.4617, 7.74807),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (12.6108, 1.8522e-04, -2.2686e-06, 0.0, 0.0),
    9: (-100.0, 7.7752e-04, 2.5918e-05, -2.1367e-06, 9.212e-08),
    11: (-0.2317, -9.4599e-05, 6.2574e-06, 0.0, 0.0),
    15: (-100.0, 1.0361e-03, 6.2656e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.658, 0.9, (1.90366, 31.31)),  # 1
        (16.7546, 3.6, (1.603, 65.47)),
        (173.7135, d3, None),
        (21.9913, 0.8, (1.85135, 40.1)),
        (5.0876, 3.2, None),  # 5
        (-6.8073, 0.7, (1.755, 52.29)),
        (21.2947, 0.3, None),
        (8.0515, 1.5, (1.82114, 24.06)),
        (209.2176, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.8173, 1.7, (1.7433, 49.32)),
        (10.9922, 0.1, None),
        (6.8149, 0.8, (1.90366, 31.31)),
        (2.8338, 3.1, (1.59201, 67.05)),
        (-25.9491, 0.3, None),  # 15
        (0.0, 0.7, None),
        (18.7998, 0.7, (1.883, 40.77)),
        (9.218, d18, None),
        (11.1802, 1.2, (1.5168, 64.12)),
        (28.5786, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.12)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, 0.93413, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

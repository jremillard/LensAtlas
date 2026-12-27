"""US7471453B2/embodiment-6: zoom lens, 9 elements, 5.84 to 23.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d12, d18, d20, d22; F/4 is assumed, no result depends on it
    1: (5.84, 4.0, 0.8, 26.002, 0.799, 5.991, 1.079841),
    2: (11.6, 4.0, 9.959, 12.58, 5.097, 5.952, 1.078711),
    3: (23.19, 4.0, 17.001, 0.455, 11.028, 5.115, 1.11599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.54e-04, 1.08e-05, -7.97e-08, -3.59e-10),
    10: (0.0, -2.47e-04, 1.11e-05, -1.05e-07, -2.62e-10),
    16: (0.0, 2.56e-05, -1.53e-05, 2.75e-06, -1.65e-07),
    19: (0.0, -9.85e-05, 1.04e-06, -5.24e-08, 5.15e-10),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.145, 1.0, (1.84666, 23.8)),  # 1
        (19.462, 9.241, None),
        (0.0, 20.0, (1.84666, 23.8)),
        (0.0, 0.3, None),
        (26.445, 4.025, (1.72, 50.3)),  # 5
        (-195.628, d6, None),
        (44.928, 1.0, (1.8061, 33.3)),
        (8.149, 4.685, None),
        (-30.882, 0.8, (1.66547, 55.2)),
        (31.268, 0.792, None),  # 10
        (22.734, 2.3, (1.84666, 23.8)),
        (-62.669, d12, None),  # 12: stop
        (0.0, 0.9, None),
        (17.19, 4.003, (1.72916, 54.7)),
        (-51.573, 1.619, None),  # 15
        (7.269, 2.498, (1.66547, 55.2)),
        (-1747.278, 0.7, (1.84666, 23.8)),
        (5.832, d18, None),
        (7.982, 2.15, (1.8047, 41)),
        (15.306, d20, None),  # 20
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d22, None),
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

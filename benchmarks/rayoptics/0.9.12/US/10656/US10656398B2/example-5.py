"""US10656398B2/example-5: zoom lens, 16 elements, 12.241 to 98.028 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d21, d24, d28
    1: (12.241, 4.08, 0.6, 63.803, 2.5, 5.478, 18.479),
    2: (34.633, 4.08, 20.3, 28.711, 6.739, 19.778, 15.332),
    3: (98.028, 4.08, 36.609, 1.0, 21.329, 16.262, 15.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.6297e-06, 2.5958e-08, -2.1256e-11, 0.0),
    7: (0.0, -2.0264e-05, -9.4477e-08, 2.9605e-10, -2.2803e-12),
    11: (0.0, 7.7031e-06, -6.1316e-08, 2.1189e-12, 0.0),
    12: (0.0, 6.7012e-07, -5.7023e-08, 0.0, 0.0),
    14: (0.0, -8.1238e-06, 2.4677e-08, -3.5824e-11, 5e-14),
    15: (0.0, 2.1718e-05, 1.714e-08, 0.0, 0.0),
    27: (0.0, -2.1241e-05, 1.3862e-08, 0.0, 0.0),
    28: (0.0, 5.1554e-06, -2.0026e-08, 3.4886e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d21, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.408, 2.0, (1.85478, 24.8)),  # 1
        (59.668, 5.539, (1.497, 81.61)),
        (235.475, 0.15, None),
        (53.577, 4.446, (1.497, 81.61)),
        (233.265, d5, None),  # 5
        (198.906, 1.8, (1.8061, 40.92)),
        (14.495, 11.3, None),
        (-22.422, 1.2, (1.497, 81.61)),
        (369.232, 4.042, (1.85478, 24.8)),
        (-33.522, 0.47, None),  # 10
        (-30.265, 1.2, (1.8061, 40.92)),
        (-52.305, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (24.819, 6.0, (1.58313, 59.38)),
        (-59.945, 0.966, None),  # 15
        (45.695, 6.394, (1.54814, 45.79)),
        (-29.322, 1.0, (1.83481, 42.73)),
        (-40.872, 0.512, None),
        (-430.143, 1.0, (1.90366, 31.32)),
        (16.022, 8.019, (1.497, 81.61)),  # 20
        (-29.237, d21, None),
        (76.02, 1.0, (1.883, 40.8)),
        (11.751, 1.96, (1.89286, 20.36)),
        (15.63, d24, None),
        (-70.763, 1.0, (1.83481, 42.73)),  # 25
        (110.058, 0.3, None),
        (33.654, 7.739, (1.497, 81.61)),
        (-20.834, d28, None),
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

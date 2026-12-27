"""US7006302B2/example-10: zoom lens, 8 elements, 38.819 to 144.764 mm, f/5.24 to 13.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d12, d16
    1: (38.819, 5.24, 5.48, 10.13, 8.0),
    2: (75.502, 8.4, 13.55, 5.0, 23.86),
    3: (144.764, 13.81, 18.8, 1.5, 52.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.1091e-05, 5.3591e-06, -1.0381e-07, 4.9115e-09),
    12: (0.0, 6.6667e-05, 4.7157e-06, -1.6682e-07, 6.6164e-09),
    13: (0.0, -1.6119e-05, -3.0057e-06, 4.696e-08, -2.1369e-10),
    14: (0.0, -1.3999e-04, -3.6689e-06, 4.4601e-08, -2.5354e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-24.318, 1.2, (1.84666, 23.78)),  # 1
        (-32.261, 0.2, None),
        (21.713, 3.2, (1.497, 81.54)),
        (-131.492, d4, None),
        (0.0, 1.36, None),  # 5: stop
        (-25.441, 1.0, (1.84666, 23.78)),
        (-154.058, 0.51, None),
        (27.918, 3.39, (1.62004, 36.26)),
        (-6.422, 1.0, (1.788, 47.37)),
        (41.155, 0.42, None),  # 10
        (27.95, 3.61, (1.58213, 59.28)),
        (-10.269, d12, None),
        (-66.821, 3.13, (1.52542, 55.78)),
        (-116.419, 2.78, None),
        (-11.002, 1.5, (1.7725, 49.6)),  # 15
        (-664.086, d16, None),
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

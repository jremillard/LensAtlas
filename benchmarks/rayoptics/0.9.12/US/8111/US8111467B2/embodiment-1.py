"""US8111467B2/embodiment-1: zoom lens, 8 elements, 4.65 to 13.52 mm, f/3.47 to 4.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d11, d14, d18
    1: (4.65, 3.47, 0.35, 3.871, 5.086, 6.483),
    2: (7.81, 3.97, 2.236, 1.985, 3.033, 8.536),
    3: (13.52, 4.66, 3.87, 0.35, 1.021, 10.548),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -0.000318865, 2.18653e-05, -1.79184e-06, 1.20754e-07),
    6: (0.0, 2.81187e-05, 3.29931e-05, -2.77126e-06, 1.61242e-07),
    12: (0.0, -0.000477065, -0.000229241, 6.68947e-05, -8.32781e-06),
    13: (0.0, 0.000495287, -0.000240141, 6.73197e-05, -8.10232e-06),
    15: (0.0, -0.00127021, -0.000248685, 5.54311e-05, -8.25283e-06),
    16: (0.0, 0.00141726, -0.000222841, 4.9901e-05, -7.9276e-06),
}  # fmt: skip


def rows(d6, d11, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.991, 0.52, (1.92286, 20.88)),  # 1
        (8.288, 1.155, None),
        (0.0, 5.9, (1.7589, 43.93)),
        (0.0, 0.2, None),
        (8.528, 1.594, (1.77377, 47.17)),  # 5
        (-15.074, d6, None),
        (25.8, 0.38, (1.83481, 42.72)),
        (4.616, 0.779, None),
        (-5.502, 0.33, (1.7725, 49.62)),
        (9.595, 0.754, (1.94595, 17.98)),  # 10
        (-65.051, d11, None),
        (6.541, 1.078, (1.4971, 81.56)),
        (-17.855, 0.674, None),
        (0.0, d14, None),  # 14: stop
        (4.137, 1.525, (1.4971, 81.56)),  # 15
        (-12.618, 0.48, None),
        (5.146, 0.4, (1.94595, 17.98)),
        (3.166, d18, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 0.9, None),  # 20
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

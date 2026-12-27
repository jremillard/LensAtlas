"""US8253845B2/example-6: zoom lens, 9 elements, 5.17 to 24.37 mm, f/3.93 to 6.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.17, 3.93, 0.3, 9.375, 3.772, 2.981, 0.006818),
    2: (11.23, 4.66, 5.341, 2.968, 3.372, 5.911, 0.016926),
    3: (24.37, 6.06, 10.917, 0.73, 10.595, 3.369, 0.031877),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-4.61387787, 8.13204378e-04, -5.53037663e-03, -4.64110812e-03, 8.727209e-04, -2.58331158e-04, -3.06479538e-04, 9.77868234e-05, -7.21253379e-06),
    15: (-0.90248406, 2.02614939e-03, -4.44681983e-03, 7.28542019e-04, -3.8814689e-03, 1.72529579e-03, 4.16028769e-04, -5.95600076e-04, 1.59494294e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.506, 0.63, (1.94595, 17.98)),  # 1
        (14.9504, 2.31, (1.83481, 42.71)),
        (-938.1489, d3, None),
        (986.9091, 0.54, (1.883, 40.76)),
        (4.8417, 1.65, None),  # 5
        (113.4935, 0.51, (1.883, 40.76)),
        (9.7605, 0.13, None),
        (6.8766, 1.95, (1.92286, 20.88)),
        (30.108, d9, None),
        (0.0, 0.8, None),  # 10: stop
        (3.5538, 3.02, (1.62041, 60.29)),
        (-9.531, 0.6, (1.92, 21.55)),
        (39.7011, 0.2, None),
        (5.3459, 0.89, (1.56865, 58.62)),
        (3.3722, d15, None),  # 15
        (8.9999, 1.8, (1.60934, 47.74)),
        (40.0, d17, None),
        (0.0, 0.85, (1.5168, 64.2)),
        (0.0, d19, None),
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
print(json.dumps(out))

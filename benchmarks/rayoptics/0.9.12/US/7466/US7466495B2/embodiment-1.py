"""US7466495B2/embodiment-1: zoom lens, 8 elements, 6.53 to 18.22 mm, f/3.58 to 5.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d7, d11, d14, d16
    1: (6.53, 3.58, 0.5, 4.878, 9.837, 3.073),
    2: (10.91, 4.24, 3.408, 1.976, 6.533, 6.371),
    3: (18.22, 5.6, 4.729, 0.635, 2.297, 10.627),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 3.9596e-05, -9.9683e-06, 5.0547e-07, -3.7287e-08),
    7: (0.0, 0.00012157, -8.5842e-06, 2.2163e-07, -2.4349e-08),
    9: (0.0, -0.0014, 8.7387e-05, -1.8237e-05, 1.4141e-06),
    12: (0.0, -3.7302e-05, 0.00013268, -1.4089e-05, 8.5456e-07),
    13: (0.0, 0.0004124, 0.00010581, -7.9961e-06, 4.8027e-07),
    15: (0.0, -0.00030719, 1.0178e-06, 1.7193e-07, -2.2714e-08),
}  # fmt: skip


def rows(d7, d11, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.615, 0.6, (1.834, 37.34)),  # 1
        (6.878, 1.7, None),
        (0.0, 3.5, (1.834, 37.34)),
        (0.0, 3.5, (1.834, 37.34)),
        (0.0, 0.2, None),  # 5
        (20.631, 2.0, (1.76802, 49.24)),
        (-11.95, d7, None),
        (-22.339, 0.4, (1.5247, 56.24)),
        (49.436, 0.5, None),
        (-9.832, 0.4, (1.78864, 39.58)),  # 10
        (11.596, d11, None),
        (12.38, 1.5, (1.58313, 59.46)),
        (-18.873, 0.1, None),
        (0.0, d14, None),  # 14: stop
        (10.506, 1.646, (1.5247, 56.24)),  # 15
        (-13.545, d16, None),
        (17.434, 0.7, (1.92286, 20.88)),
        (6.195, 1.5, None),
        (13.522, 1.5, (1.5247, 56.24)),
        (-45.934, 9.879, None),  # 20
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 0.6, None),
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

"""US8411370B2/embodiment-2: zoom lens, 10 elements, 4.8 to 51.67 mm, f/2.89 to 4.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19
    1: (4.8, 2.89, 0.35, 10.55, 4.917, 5.194),
    2: (15.54, 3.81, 10.049, 3.481, 6.498, 9.752),
    3: (51.67, 4.66, 19.152, 0.4, 16.447, 4.464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (13.4053, 2.22759e-03, -1.11778e-04, 2.25695e-06, -1.8015e-08),
    7: (0.0, 2.19428e-03, 1.9241e-05, 4.09356e-06, -4.54139e-07),
    10: (1.71866, -2.18187e-03, 1.30981e-04, -8.25137e-06, 0.0),
    11: (0.0, -1.38097e-03, 1.01622e-04, -6.74912e-06, 9.86458e-08),
    13: (0.0, -8.07334e-04, -8.36065e-06, -1.33902e-06, 0.0),
    18: (0.0, -7.95246e-05, 3.26402e-06, -5.67677e-08, -1.9457e-10),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.75, 0.7, (1.92286, 20.88)),  # 1
        (26.121, 2.268, (1.59282, 68.624)),
        (499.927, 0.15, None),
        (21.631, 2.025, (1.72916, 54.674)),
        (67.685, d5, None),  # 5
        (795.746, 0.4, (1.80139, 45.45)),
        (5.72, 2.461, None),
        (-21.75, 0.45, (1.8042, 46.503)),
        (10.25, 0.2, None),
        (7.8, 1.252, (1.94595, 17.98)),  # 10
        (22.185, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.672, 2.15, (1.68893, 31.161)),
        (12.596, 0.8, (1.94595, 17.98)),
        (4.85, 0.34, None),  # 15
        (10.316, 1.23, (1.618, 63.39)),
        (-10.316, d17, None),
        (10.717, 1.575, (1.4971, 81.56)),
        (50.0, d19, None),
        (0.0, 0.3, (1.5168, 64.2)),  # 20
        (0.0, 1.0, None),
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

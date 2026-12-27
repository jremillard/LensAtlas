"""US7656589B2/table-24: zoom lens, 12 elements, 4.78 to 45.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d20, d24; F/4 is assumed, no result depends on it
    1: (4.78, 4.0, 0.65, 15.893, 4.335, 3.289, 0.909566),
    2: (14.72, 4.0, 8.144, 4.673, 8.685, 8.897, 0.919299),
    3: (45.18, 4.0, 20.363, 1.15, 12.257, 5.385, 0.917304),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.9e-05, -5.46e-07, -6.32e-09, 2.94e-10),
    7: (-1.0, -3.63e-04, -2.27e-05, 1.26e-06, -9.26e-08),
    15: (-1.0, -1.3e-03, -3.51e-05, -8.43e-06, 5.96e-07),
    22: (-1.0, 9.93e-04, -1.04e-04, 6.47e-06, -1.61e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.739, 0.9, (1.84666, 23.8)),  # 1
        (26.938, 3.3, (1.497, 81.6)),
        (-162.75, 0.15, None),
        (21.217, 2.487, (1.72916, 54.7)),
        (48.287, d5, None),  # 5
        (169.698, 1.0, (1.8047, 41)),
        (4.837, 3.4, None),
        (-9.955, 0.7, (1.6968, 55.5)),
        (159.199, 0.282, None),
        (22.962, 1.5, (1.92286, 20.9)),  # 10
        (-33.053, d11, None),  # 11: stop
        (0.0, 0.3, None),
        (4.96, 1.963, (1.48749, 70.4)),
        (628.529, 1.684, None),
        (13.124, 1.325, (1.80359, 40.8)),  # 15
        (-104.389, 0.6, (1.84666, 23.8)),
        (7.829, d17, None),
        (14.496, 2.4, (1.48749, 70.4)),
        (-15.887, 0.67, (1.84666, 23.8)),
        (-25.725, d20, None),  # 20
        (-60.551, 0.924, (1.51443, 63.3)),
        (-18.498, 1.188, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d24, None),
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

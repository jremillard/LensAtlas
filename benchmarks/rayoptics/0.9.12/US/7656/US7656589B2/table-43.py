"""US7656589B2/table-43: zoom lens, 12 elements, 4.78 to 45.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d20, d24; F/4 is assumed, no result depends on it
    1: (4.78, 4.0, 0.766, 15.03, 3.631, 3.634, 0.879207),
    2: (23.0, 4.0, 13.812, 2.654, 8.446, 9.934, 0.884587),
    3: (45.97, 4.0, 20.16, 0.8, 12.882, 5.52, 0.893228),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 5.48e-05, 0.0, 0.0, 0.0),
    7: (-1.0, -4.22e-04, -1.54e-05, 1.08e-06, -7.3e-08),
    15: (-1.0, -1.18e-03, -1.78e-05, -6.66e-06, 3.1e-07),
    22: (-1.0, 1.29e-03, -1.26e-04, 6.93e-06, -1.52e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.247, 0.9, (1.84666, 23.8)),  # 1
        (26.516, 3.57, (1.497, 81.6)),
        (-190.502, 0.15, None),
        (21.013, 2.62, (1.72916, 54.7)),
        (47.607, d5, None),  # 5
        (0.0, 1.0, (1.8047, 41)),
        (4.853, 3.478, None),
        (-9.469, 0.7, (1.64, 60.2)),
        (134.781, 0.282, None),
        (23.257, 1.64, (1.92286, 20.9)),  # 10
        (-33.553, d11, None),  # 11: stop
        (0.0, 0.3, None),
        (5.238, 2.123, (1.497, 81.6)),
        (2000.0, 1.683, None),
        (12.868, 1.5, (1.80359, 40.8)),  # 15
        (-500.0, 0.6, (1.84666, 23.8)),
        (7.963, d17, None),
        (14.67, 2.4, (1.48749, 70.4)),
        (-15.86, 0.67, (1.84666, 23.8)),
        (-26.034, d20, None),  # 20
        (-65.328, 1.064, (1.5168, 64.2)),
        (-15.959, 1.188, None),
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

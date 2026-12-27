"""US7656589B2/table-5: zoom lens, 11 elements, 4.78 to 45.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d23; F/4 is assumed, no result depends on it
    1: (4.78, 4.0, 0.6, 15.152, 4.348, 2.969, 0.944763),
    2: (14.73, 4.0, 9.961, 5.698, 7.804, 5.996, 0.971337),
    3: (45.08, 4.0, 20.373, 1.27, 12.67, 2.186, 0.961303),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 1.35e-04, -3.04e-06, -5.65e-08, 1.43e-09),
    7: (-1.0, -1.99e-04, -1.57e-05, 1.49e-06, -1.52e-07),
    15: (-1.0, -1.72e-03, -5.5e-05, -1.67e-05, 1.01e-06),
    20: (-1.0, -3.54e-04, 4.64e-05, -2.8e-06, 9.02e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.485, 0.8, (1.84666, 23.8)),  # 1
        (27.054, 3.3, (1.497, 81.6)),
        (-154.962, 0.15, None),
        (21.339, 2.3, (1.72916, 54.7)),
        (48.072, d5, None),  # 5
        (123.201, 1.0, (1.8047, 41)),
        (4.796, 3.12, None),
        (-12.82, 0.6, (1.6968, 55.5)),
        (37.938, 0.2, None),
        (16.039, 1.43, (1.92286, 20.9)),  # 10
        (-59.796, d11, None),  # 11: stop
        (0.0, 0.3, None),
        (4.472, 1.891, (1.48749, 70.4)),
        (580.442, 1.376, None),
        (9.932, 1.535, (1.80359, 40.8)),  # 15
        (-35.991, 0.6, (1.84666, 23.8)),
        (5.997, d17, None),
        (10.643, 1.4, (1.48749, 70.4)),
        (49.419, d19, None),
        (19.327, 0.9, (1.51443, 63.3)),  # 20
        (97.2, 0.6, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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

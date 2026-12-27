"""US7986467B2/table-20: zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.87 to 5.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12, d14
    1: (3.71, 2.87, 1.1, 6.77, 2.8, 2.0),
    2: (6.25, 3.86, 2.46, 3.07, 5.7, 1.44),
    3: (10.57, 5.54, 1.1, 0.5, 9.97, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.811e-04, 2.006e-05, -8.461e-06, 2.223e-07),
    6: (0.0, -6.149e-04, 2.431e-05, -8.55e-06, 3.566e-07),
    7: (0.0, 4.607e-04, 2.282e-05, -6.149e-06, 4.258e-07),
    9: (0.0, -3.08e-03, -1.066e-04, -5.394e-05, -6.422e-06),
    10: (0.0, 7.688e-03, -9.015e-04, 6.406e-06, 0.0),
    12: (0.0, -3.686e-03, 1.314e-03, 6.78e-04, -2.684e-04),
    14: (0.0, 7.702e-03, -1.335e-05, -3.161e-06, 2.825e-06),
}  # fmt: skip


def rows(d6, d8, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.437, 0.6, (1.834, 37.3)),  # 1: stop
        (6.349, 1.31, None),
        (0.0, 5.5, (1.834, 37.3)),
        (0.0, 0.2, None),
        (14.351, 1.3, (1.583, 30)),  # 5
        (-12.075, d6, None),
        (-9.513, 0.5, (1.53, 55.8)),
        (13.751, d8, None),
        (3.257, 1.51, (1.583, 59.5)),
        (-5.515, 0.35, None),  # 10
        (12.239, 1.4, (1.821, 24.1)),
        (2.636, d12, None),
        (-5.854, 1.16, (1.53, 55.8)),
        (-3.167, d14, None),
        (0.0, 0.5, (1.517, 64.2)),  # 15
        (0.0, 0.5, None),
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

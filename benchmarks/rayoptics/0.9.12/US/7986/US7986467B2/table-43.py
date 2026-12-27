"""US7986467B2/table-43: zoom lens, 6 elements, 4 to 11.43 mm, f/2.87 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d10, d12
    1: (4.0, 2.87, 1.2, 7.07, 2.91, 1.65),
    2: (6.76, 3.88, 2.71, 3.01, 5.69, 1.42),
    3: (11.43, 5.6, 1.2, 0.5, 10.03, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.591e-03, 2.435e-05, -2.102e-06, 6.452e-08),
    4: (0.0, 1.004e-03, -2.383e-05, 6.268e-06, -3.38e-07),
    5: (0.0, 6.955e-04, -3.026e-05, 1.231e-05, -1.212e-06),
    7: (0.0, -3.196e-03, -2.774e-05, -7.875e-05, 5.035e-06),
    8: (0.0, 8.604e-03, -1.117e-03, 7.686e-05, 0.0),
    10: (0.0, -8.872e-03, 1.42e-03, 4.231e-04, -3.738e-04),
    12: (0.0, 8.084e-03, 5.831e-04, -1.224e-04, 1.494e-05),
}  # fmt: skip


def rows(d4, d6, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6.375, 5.7, (1.834, 37.3)),  # 1: stop
        (0.0, 0.2, None),
        (10.751, 1.3, (1.583, 30)),
        (-14.899, d4, None),
        (-6.014, 0.5, (1.53, 55.8)),  # 5
        (-80.168, d6, None),
        (3.309, 1.5, (1.583, 59.5)),
        (-5.511, 0.4, None),
        (8.413, 1.4, (1.821, 24.1)),
        (2.153, d10, None),  # 10
        (-7.699, 1.47, (1.53, 55.8)),
        (-2.972, d12, None),
        (0.0, 0.5, (1.517, 64.2)),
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

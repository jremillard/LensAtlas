"""US7986467B2/table-7: zoom lens, 6 elements, 3.71 to 10.58 mm, f/2.87 to 5.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12
    1: (3.71, 2.87, 1.1, 7.18, 3.2),
    2: (6.25, 3.82, 2.78, 3.12, 5.58),
    3: (10.58, 5.51, 1.1, 0.6, 9.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.494e-04, -6.218e-05, 9.711e-06, 0.0),
    6: (0.0, -4.511e-04, -7.505e-05, 1.61e-05, -5.048e-07),
    7: (0.0, 7.153e-04, 1.131e-05, 6.331e-06, -1.483e-06),
    9: (0.0, -3.685e-03, -1.198e-04, -3.954e-05, -5.471e-06),
    10: (0.0, 8.412e-03, -8.762e-04, 1.886e-05, 0.0),
    12: (0.0, -4.032e-03, 3.707e-04, 1.72e-03, -5.972e-04),
    13: (0.0, 2.564e-03, 0.0, 0.0, 0.0),
    14: (0.0, 1.201e-02, -3.288e-04, 3.939e-06, 7.719e-06),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.027, 0.6, (1.834, 37.3)),  # 1: stop
        (6.516, 1.29, None),
        (0.0, 5.5, (1.834, 37.3)),
        (0.0, 0.2, None),
        (76.069, 1.33, (1.583, 30)),  # 5
        (-8.017, d6, None),
        (-5.286, 0.5, (1.53, 55.8)),
        (-68.485, d8, None),
        (3.166, 1.71, (1.583, 59.5)),
        (-5.144, 0.4, None),  # 10
        (10.688, 1.4, (1.821, 24.1)),
        (2.232, d12, None),
        (-6.751, 1.49, (1.53, 55.8)),
        (-3.004, 1.1, None),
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

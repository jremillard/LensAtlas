"""US7952813B2/table-7: zoom lens, 6 elements, 6.3 to 18.89 mm, f/3 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (6.3, 3.0, 12.24, 4.23, 2.62),
    2: (10.85, 4.0, 5.09, 8.88, 1.9),
    3: (18.89, 5.6, 0.36, 15.4, 1.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.758e-05, -8.4596e-06, -2.6292e-07, 5.3175e-08),
    4: (0.0, -3.6397e-04, -2.0857e-06, 7.7876e-07, 2.784e-08),
    8: (0.0, -2.353e-03, 1.1651e-03, -6.3739e-04, 9.9856e-05),
    9: (0.0, 1.7509e-03, 1.4398e-03, -6.8857e-04, 1.301e-04),
    10: (0.0, 4.5973e-04, -4.2921e-05, 6.4782e-06, -2.0012e-07),
    11: (0.0, -4.7593e-05, -1.3251e-04, 1.2461e-05, -3.2817e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.882, 0.7, (1.7725, 49.6)),  # 1: stop
        (5.84, 1.62, None),
        (8.361, 1.49, (1.632, 23)),
        (14.614, d4, None),
        (4.697, 1.77, (1.883, 40.8)),  # 5
        (-9.069, 0.5, (1.76182, 26.5)),
        (15.47, 0.38, None),
        (10.876, 0.59, (1.632, 23)),
        (3.955, d9, None),
        (21.862, 1.69, (1.54358, 55.7)),  # 10
        (-16.673, d11, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.574334, None),  # 15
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

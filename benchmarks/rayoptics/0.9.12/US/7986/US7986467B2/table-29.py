"""US7986467B2/table-29: zoom lens, 6 elements, 3.7 to 10.57 mm, f/2.86 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12, d14
    1: (3.7, 2.86, 1.1, 6.72, 2.6, 2.01),
    2: (6.25, 3.89, 2.3, 3.31, 5.55, 1.27),
    3: (10.57, 5.68, 1.1, 0.6, 9.82, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.045e-04, -9.237e-06, -1.73e-06, 6.905e-08),
    5: (0.0, -1.192e-03, 1.486e-05, -1.052e-05, 0.0),
    6: (0.0, -1.036e-03, 5.4e-05, -1.485e-05, 4.273e-07),
    7: (0.0, 4.2e-04, 7.773e-05, -1.508e-05, 9.323e-07),
    9: (0.0, -3.199e-03, -1.34e-04, -4.464e-05, -1.287e-05),
    10: (0.0, 9.729e-03, -1.112e-03, 4.705e-06, 0.0),
    12: (0.0, -4.979e-03, 1.216e-03, 1.622e-03, -6.223e-04),
    13: (0.0, -6.854e-03, 0.0, 0.0, 0.0),
    14: (0.0, 3.363e-03, 1.632e-03, -3.694e-04, 4.36e-05),
}  # fmt: skip


def rows(d6, d8, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.017, 0.6, (1.583, 30)),  # 1: stop
        (5.949, 1.32, None),
        (0.0, 5.5, (1.607, 27)),
        (0.0, 0.2, None),
        (8.876, 1.37, (1.607, 27)),  # 5
        (-18.969, d6, None),
        (-15.671, 0.5, (1.53, 55.8)),
        (8.08, d8, None),
        (3.089, 1.55, (1.583, 59.5)),
        (-5.031, 0.4, None),  # 10
        (25.163, 1.4, (1.821, 24.1)),
        (2.595, d12, None),
        (-5.362, 1.43, (1.53, 55.8)),
        (-2.736, d14, None),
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

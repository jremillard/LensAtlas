"""US8405918B2/embodiment-1: zoom lens, 6 elements, 5.15 to 19.36 mm, f/2.99 to 6.42. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.15, 2.99, 14.548, 4.094, 2.747),
    2: (9.78, 4.11, 5.797, 8.954, 2.51),
    3: (19.36, 6.42, 0.9, 18.329, 2.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -6.1e-05, -1.1e-05, 4.207698e-07, -6.180496e-09),
    4: (-1.0, -3.35546e-04, -1.1e-05, 4.101066e-07, -9.272325e-09),
    9: (-1.0, -7.95692e-03, -7.76325e-04, 9.3e-05, -1e-05),
    10: (-1.0, -3.85866e-03, -3.58236e-04, 8.7e-05, -3e-06),
    11: (-1.0, 1.06443e-03, -1.60388e-04, 9e-06, -1.805444e-07),
    12: (-1.0, 2.03564e-03, -2.36486e-04, 1.3e-05, -2.477782e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-86.8225, 0.6, (1.618, 63.4)),  # 1
        (6.4588, 2.114, None),
        (12.7875, 1.52, (1.63219, 23)),
        (26.0, d4, None),
        (0.0, -0.3, None),  # 5: stop
        (5.0186, 2.722, (1.88047, 40.1)),
        (-5.2745, 0.532, (1.76182, 26.6)),
        (5.708, 0.622, None),
        (8.6863, 0.9, (1.5247, 56.2)),
        (7.7379, d10, None),  # 10
        (20.4331, 1.6, (1.5247, 56.2)),
        (-12.9366, d12, None),
        (0.0, 0.1, (1.45847, 67.8)),
        (0.0, 0.0, None),
        (0.0, 0.5, (1.56883, 56)),  # 15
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

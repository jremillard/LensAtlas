"""US7978420B2/embodiment-3: zoom lens, 6 elements, 4.38 to 20.61 mm, f/2.48 to 6.42. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d4, d10, d12, d17
    1: (4.38, 2.48, 14.425, 3.758, 2.384, 0.031667),
    2: (9.49, 3.8, 5.477, 10.376, 1.5, -0.00738),
    3: (20.61, 6.42, 0.7, 21.871, 1.6, 0.002486),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.7584, -6.0635e-05, 6.2461e-06, -1.6799e-07, 1.1851e-09),
    2: (-0.60905, -6.2646e-04, 6.155e-05, -1.3463e-06, 2.5444e-09),
    3: (0.54261, -1.1723e-03, 5.0401e-05, -1.6284e-06, 2.1009e-08),
    4: (-7.2854, -6.4089e-04, 3.9042e-05, -1.4072e-06, 2.121e-08),
    5: (0.51964, -1.7492e-03, -1.2615e-04, -1.3862e-06, -1.2258e-06),
    6: (43.818, -8.9783e-04, -1.0566e-06, -6.6201e-06, -4.426e-07),
    10: (0.88173, 1.7989e-03, -3.0656e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.054, 0.8, (1.85135, 40.1)),  # 1
        (5.024, 1.694, None),
        (8.3652, 1.906, (2.00178, 19.3)),
        (14.8327, d4, None),
        (5.0, 1.669, (1.62263, 58.16)),  # 5
        (-33.55, 0.1, None),
        (0.0, 0.0, None),  # 7: stop
        (14.486, 1.631, (1.83481, 42.72)),
        (-5.082, 0.4, (1.68893, 31.16)),
        (4.299, d10, None),  # 10
        (23.268, 1.65, (1.76802, 49.24)),
        (-28.8603, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.56883, 56.04)),  # 15
        (0.0, 0.6, None),
        (0.0, d17, None),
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

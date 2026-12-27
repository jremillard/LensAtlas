"""US11300764B2/example-6: zoom lens, 13 elements, 16.494 to 68.018 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22
    1: (16.494, 4.12, 0.8, 19.977, 2.498, 7.702),
    2: (34.108, 4.12, 15.581, 6.249, 4.682, 15.844),
    3: (68.018, 4.12, 36.54, 1.786, 3.255, 28.468),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    8: (0.0, 4.7373189e-05, -9.6054676e-06, -4.9995523e-07, 1.8214891e-07, -8.7603437e-09, -1.0127774e-09, 6.8101188e-11),
    9: (0.0, 2.5192973e-05, -1.0829721e-05, -2.8512812e-07, 1.8202868e-07, -9.8345504e-09, -1.0026794e-09, 7.7857893e-11),
    13: (0.0, -6.3293482e-05, 6.7008866e-06, -2.2724721e-06, 1.5488404e-07, 1.0364797e-08, -2.2613856e-09, 4.1839797e-12),
    14: (0.0, -5.7886884e-05, 1.9094374e-06, -1.6043189e-06, 2.4076072e-07, -8.6072636e-09, -2.7327284e-09, 1.7631883e-10),
    18: (0.0, -5.6626742e-05, -1.7898609e-05, 9.0631618e-06, -2.5725642e-06, 4.0370075e-07, -3.1983972e-08, 8.8530237e-10),
    19: (0.0, 2.3149554e-05, -3.4762525e-06, 5.4719541e-06, -1.9400684e-06, 3.028651e-07, -2.1697419e-08, 4.7630221e-10),
    23: (0.0, -2.4360205e-05, 4.8569381e-06, -1.8355027e-07, -6.6976288e-09, 9.802194e-10, -4.840713e-11, 1.0659909e-12),
    24: (0.0, -7.3443391e-06, -9.4393343e-07, 4.6339658e-07, -2.2416225e-08, -1.6054852e-09, 1.6800329e-10, -3.9963385e-12),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (195.53115, 1.5, (1.85896, 22.73)),  # 1
        (86.76544, 5.023, (1.7272, 55.14)),
        (1574.16747, 0.15, None),
        (59.25939, 4.789, (1.74873, 53.13)),
        (176.68922, d5, None),  # 5
        (95.14642, 0.9, (1.73147, 54.85)),
        (11.67452, 8.554, None),
        (-22.02773, 1.5, (1.6935, 53.2)),
        (-73.73379, 0.863, None),
        (181.48116, 2.29, (1.95906, 17.47)),  # 10
        (-90.14539, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (18.98763, 5.806, (1.68948, 31.02)),
        (-103.40755, 0.15, None),
        (46.67854, 0.6, (1.847, 22.65)),  # 15
        (12.35452, 2.337, (1.59597, 60.18)),
        (16.67564, 1.6, None),
        (16.3708, 5.591, (1.497, 81.61)),
        (-18.28048, d19, None),
        (115.11383, 2.111, (1.89286, 20.36)),  # 20
        (-72.73789, 0.61, (1.738, 32.33)),
        (17.3817, d22, None),
        (-194.24953, 5.0, (1.58313, 59.38)),
        (-35.49614, 15.307, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 25
        (0.0, 1.0, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

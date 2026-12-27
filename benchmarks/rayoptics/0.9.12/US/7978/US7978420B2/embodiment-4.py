"""US7978420B2/embodiment-4: zoom lens, 6 elements, 4.38 to 20.61 mm, f/2.15 to 5.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11, d13, d18
    1: (4.38, 2.15, 15.598, 3.982, 2.025, 0.030467),
    2: (9.49, 3.25, 6.224, 10.19, 1.5, -0.009714),
    3: (20.61, 5.52, 1.443, 21.954, 1.6, 0.010632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (11.295, -9.8787e-05, 3.3542e-06, -1.5746e-07, 1.4098e-09),
    2: (-0.34513, -1.1329e-03, 5.9182e-05, -1.6953e-06, -5.9497e-09),
    3: (-0.1792, -1.4052e-03, 5.9576e-05, -1.7207e-06, 2.0002e-08),
    4: (-9.8487, -7.6071e-04, 3.9461e-05, -1.5936e-06, 2.5662e-08),
    6: (-0.50232, -2.4883e-04, -1.9188e-05, 0.0, 0.0),
    7: (-129.29, -3.7051e-04, 5.2448e-06, 0.0, 0.0),
    11: (0.35885, 1.0322e-03, 2.2883e-05, 0.0, 0.0),
    12: (0.0, -3.8673e-04, 2.9998e-05, -1.2342e-06, 1.9346e-08),
}  # fmt: skip


def rows(d4, d11, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.035, 0.8, (1.85135, 40.1)),  # 1
        (5.017, 1.706, None),
        (8.1534, 1.694, (2.00178, 19.3)),
        (13.7212, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.994, 1.7, (1.59201, 67.02)),
        (-100.0, 0.1, None),
        (8.346, 1.673, (1.72916, 54.67)),
        (28.702, 0.1, None),
        (10.383, 0.427, (1.82114, 24.06)),  # 10
        (3.852, d11, None),
        (26.73, 1.65, (1.76802, 49.24)),
        (-21.305, d13, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.72, None),  # 15
        (0.0, 0.5, (1.56883, 56.04)),
        (0.0, 0.6, None),
        (0.0, d18, None),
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

"""US12645059B2/example-5: zoom lens, 12 elements, 16.472 to 34.344 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d14, d18, d21, d23
    1: (16.472, 4.1, 18.363, 11.093, 1.489, 5.181, 16.944),
    2: (24.33, 4.1, 6.68, 8.466, 3.993, 4.414, 23.572),
    3: (34.344, 4.11, 0.09, 5.723, 6.088, 3.823, 31.903),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.16893355, 1.086653e-05, -6.1230899e-08, 1.0277984e-10, -4.4089606e-13, 4.739136e-16),
    4: (-1.77392052, 9.4178133e-05, -1.3196465e-07, 5.2365009e-10, -3.1608411e-12, 4.0881067e-15),
    17: (0.0, 4.222031e-05, -6.8533108e-08, 1.2488842e-09, -1.3982652e-11, 1.3273493e-14),
    18: (0.0, 8.1370459e-05, 7.5435396e-08, 5.3111752e-09, -5.1422747e-11, 3.9084096e-13),
    22: (0.0, -4.2185705e-05, 4.6898715e-07, -8.3984912e-09, 6.0274094e-11, -2.979765e-13),
    23: (-1.0, -3.4295583e-05, 2.9071859e-07, -4.0302442e-09, 1.875769e-11, -5.4371494e-14),
}  # fmt: skip


def rows(d8, d14, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.12079, 1.008, (1.8061, 40.93)),  # 1
        (18.63589, 2.544, None),
        (22.41015, 1.75, (1.80625, 40.91)),
        (12.71722, 10.122, None),
        (-45.21763, 0.609, (1.48749, 70.24)),  # 5
        (46.49956, 1.499, None),
        (33.30794, 3.292, (1.78472, 25.68)),
        (616.35193, d8, None),
        (35.5109, 1.865, (1.90101, 31.15)),
        (153.05828, 3.962, None),  # 10
        (29.9439, 0.8, (1.9698, 30.2)),
        (12.48, 4.246, (1.58313, 59.37)),
        (3004.27257, 1.0, None),
        (0.0, d14, None),  # 14: stop
        (15.77721, 5.369, (1.497, 81.54)),  # 15
        (-43.53705, 0.05, None),
        (47.48712, 2.368, (1.9515, 29.83)),
        (26.84414, d18, None),
        (112.64848, 0.9, (1.86037, 42.88)),
        (12.36541, 6.991, (1.54072, 47.23)),  # 20
        (-22.8185, d21, None),
        (-17.09252, 1.25, (1.7645, 49.1)),
        (-39.68078, d23, None),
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

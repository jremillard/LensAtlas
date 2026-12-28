"""US7679832B1/table-1: projection lens, 5 elements, 4.33 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.33 / 2

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, 0.00027529, -4.2864e-06, 2.6117e-08),
    2: (-0.7509, 1.6735e-05, 1.0624e-05, -2.001e-07),
    3: (-155.18, 4.5886e-05, -1.6573e-06, 3.5963e-08),
    4: (0.5444, -5.5833e-05, -1.8614e-06, -4.0002e-11),
    6: (-8.0789, 0.00016792, -6.4255e-06, -5.6195e-08),
    7: (-2.1242, -0.0005444, 2.1355e-05, -4.2595e-07),
    8: (-4.2559, -0.0012978, 3.6984e-05, -4.9789e-07),
    9: (-125.51, 0.00024693, -4.3858e-06, -2.7579e-08),
    10: (-13.922, 0.00034499, -6.878e-06, 1.0388e-07),
    11: (-1.0226, 9.2633e-05, -6.0336e-07, 8.1746e-08),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-90, 1.24, (1.53, 55.75)),  # 1
    (4.35, 6.84, None),
    (55, 1.55, (1.61, 26.65)),
    (-18.59, 13.52, None),
    (0.0, 5.04, None),  # 5: stop
    (21.1, 2.44, (1.53, 55.75)),
    (-8.41, 0.37, None),
    (-6.23, 1.1, (1.61, 26.65)),
    (89.99, 0.32, None),
    (11.02, 3.57, (1.53, 55.75)),  # 10
    (-7.82, 2.0, None),
    (0.0, 9.0, (1.57, 56.13)),
    (0.0, 1.0, None),
    (0.0, 1.05, (1.52, 58.57)),
    (0.0, 1.91, None),  # 15
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

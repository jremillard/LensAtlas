"""US7106522B2/embodiment-1: camera lens, 5 elements, 11.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 11.34 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, -0.000149652, 1.1782e-05, -2.6574e-07, 2.27204e-09),
    2: (-0.029739, -0.000633576, -2.0221e-06, 3.49313e-07, -3.82755e-08),
    6: (-1.173577, 0.00102349, -7.375e-05, 8.32566e-06, -2.11766e-06),
    7: (0.177981, 0.000211388, -1.19775e-05, -2.92611e-05, 1.24517e-06),
    9: (0.129121, 0.00200441, -0.000233347, 0.000182909, -2.02375e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (184.865, 1.32, (1.8061, 40.74)),  # 1
    (5.385, 1.59, None),
    (8.83, 1.86, (1.8467, 23.78)),
    (25.847, 6.043, None),
    (0.0, 0.22, None),  # 5: stop
    (4.326, 2.09, (1.6935, 53.2)),
    (-16.927, 0.22, None),
    (16.431, 0.94, (1.8211, 24.06)),
    (3.779, 11.563, None),
    (51.571, 1.59, (1.7725, 49.62)),  # 10
    (-19.128, 1.872, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 1.0, None),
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

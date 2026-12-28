"""US7085067B2/embodiment-1: zoom lens, 3 elements, 3.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.2 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, 0.0008089, 0.00018554, -2.5309e-05),
    3: (0.0, -0.0088931, 0.0022701, 0.0),
    4: (0.0, 0.019638, 0.0, 0.0081377),
    5: (0.0, -0.0064072, 0.0, -0.00048617),
    6: (0.0, 0.019293, 0.0, -0.00060999),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.149, 1.0, (1.49176, 57.4)),  # 1
    (3.273, 2.81, None),
    (1.943, 1.77, (1.48749, 70.2)),  # 3: stop
    (-8.39, 1.2, None),
    (28.031, 1.0, (1.49176, 57.4)),  # 5
    (-23.146, 2.05, None),
    (0.0, 0.8, (1.51633, 64.1)),
    (0.0, 0.0, None),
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
print(json.dumps(out))

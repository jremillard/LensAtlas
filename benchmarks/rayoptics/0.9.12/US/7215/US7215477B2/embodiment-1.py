"""US7215477B2/embodiment-1: projection lens, 11 elements, 32 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 32 / 2.3

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (-9.7692, 2.35014e-05, -7.33003e-08, 1.93473e-10, -3.46177e-13, 2.92512e-16),
    4: (-0.410696, -3.57207e-05, 6.9429e-08, -4.78851e-10, 1.20204e-12, -1.48676e-15),
    20: (238.36, -3.13625e-05, -7.54875e-08, 1.12226e-10, -1.35192e-12, 4.05599e-15),
    21: (11.273, -1.81511e-05, -2.83717e-08, -1.03937e-11, -1.14346e-13, 1.24744e-15),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.5276, 2.2, (1.603112, 60.6)),  # 1
    (22.20566, 4.82312, None),
    (30.30312, 3.80123, (1.52996, 55.8)),
    (17.5, 9.46981, None),
    (-75.96001, 2.6, (1.48749, 70.2)),  # 5
    (1208.49547, 2.57162, None),
    (77.19455, 4.35235, (1.834, 37.2)),
    (-131.562, 0.92, None),
    (37.35455, 1.9, (1.805181, 25.4)),
    (25.82421, 0.67242, None),  # 10
    (26.73313, 6.26644, (1.696797, 55.5)),
    (-148.75753, 17.874, None),
    (0.0, 9.71152, None),  # 13: stop
    (-25.38923, 1.9, (1.834, 37.2)),
    (-2398.36883, 1.25338, None),  # 15
    (-248.59224, 1.9, (1.805181, 25.4)),
    (84.32249, 0.15, None),
    (42.19698, 9.89265, (1.496999, 81.5)),
    (-23.32016, 0.5816, None),
    (-275.04475, 4.9182, (1.52996, 55.8)),  # 20
    (-70.43647, 19.79559, None),
    (49.479, 4.54606, (1.696797, 55.5)),
    (21000, 1.45, None),
    (0.0, 29.2, (1.51633, 64.1)),
    (0.0, 9.43898, None),  # 25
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

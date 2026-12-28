"""US7443599B2/example-1: zoom lens, 8 elements, 11.04 mm, f/5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 11.04 / 5.9

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (0.0, -0.002017437, 0.0003292056, -0.00013486729, 7.9547726e-06),
    10: (0.0, 0.0002572514, 0.00055210656, -0.00026707073, 2.439427e-05),
    13: (0.0, 0.002908607, -0.00043441258, 0.00037963307, -4.6505203e-05),
    14: (0.0, -0.0061190375, 0.0033172416, -0.00072960722, 3.1793106e-05),
    15: (0.0, -0.0046294312, 0.0035502266, -0.00070774457, 4.2497607e-05),
    16: (0.0, 0.0016073875, 0.00011637869, 3.1835839e-05, -1.7113415e-07),
    17: (0.0, 0.0075413753, 0.00012754936, -9.3628145e-05, 1.1323149e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.49, 0.7, (1.91048, 31.32)),  # 1
    (4.371, 1.742, None),
    (0.0, 5.0, (1.91048, 31.32)),
    (0.0, 0.1, None),
    (0.0, 0.61, (1.53431, 48.84)),  # 5
    (6.207, 1.042, (1.93323, 20.88)),
    (13.811, 0.5, None),
    (0.0, 0.01, None),  # 8: stop
    (3.629, 1.54, (1.59142, 61.25)),
    (-39.845, 0.245, None),  # 10
    (15.321, 0.61, (1.91048, 31.32)),
    (3.282, 1.799, (1.59142, 61.25)),
    (-10.094, 4.044, None),
    (-10.835, 0.7, (1.83972, 37.28)),
    (9.346, 5.892, None),  # 15
    (-54.796, 1.174, (1.60783, 28.3)),
    (-6.058, 0.3, None),
    (0.0, 0.5, (1.51872, 64.2)),
    (0.0, 0.3949, None),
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

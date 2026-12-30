"""Projection lens for a television tube, 82.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-16.197183, 1.149117e-06, -2.4727174e-09, 8.1388013e-13, -8.0439262e-17),
    2: (5.1115932, -8.8967122e-07, -8.8755521e-10, 4.2184259e-13, -6.7878695e-17),
    3: (34.294391, 1.2839024e-06, 5.5437765e-10, -1.2751304e-13, -4.582225e-18),
    4: (-1.2040746, 5.7451963e-07, -9.2368711e-11, 1.411976e-13, -3.8408993e-17),
    8: (-124.71466, 1.4982927e-06, -2.4047198e-10, 1.0682642e-12, -6.6120374e-16),
    9: (-34.169188, 2.1471051e-06, -1.3431777e-11, 1.2647815e-12, -6.7387725e-16),
    10: (0.44327094, -2.1713278e-06, 1.999473e-09, -1.4895256e-12, 6.0904636e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (90.538, 8.874, 1.5889),  # 1
    (132.56, 18.89, None),
    (-395.96, 9.5, 1.49334),
    (-121.26, 0.5, None),
    (80.34, 27.0, 1.6228),  # 5
    (-75.0, 1.5, 1.62399),
    (-7000.0, 12.692, None),
    (409.26, 7.2957, 1.49334),
    (-305.62, 27.911, None),
    (-52.317, 3.3421, 1.49334),  # 10
    (-50.132, 12.0, 1.44464),
    (0.0, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

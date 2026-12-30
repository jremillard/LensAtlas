"""Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6257e-07, -1.5118e-09, 2.122e-11, -1.6484e-13, 9.3704e-16, -2.2208e-18),
    2: (0.0, -1.1406e-07, -1.0104e-10, 8.6071e-12, 3.4449e-14, -4.1464e-16, 0.0),
    3: (0.0, 1.7219e-07, -5.3688e-10, -3.052e-12, 4.011e-14, 0.0, 0.0),
    4: (0.0, -2.9519e-08, -2.7062e-10, 2.111e-12, 7.0551e-14, 1.9574e-16, 0.0),
    6: (0.0, 2.9519e-08, 2.7062e-10, -2.111e-12, -7.0551e-14, -1.9574e-16, 0.0),
    7: (0.0, -1.7219e-07, 5.3688e-10, 3.052e-12, -4.011e-14, 0.0, 0.0),
    8: (0.0, 1.1406e-07, 1.0104e-10, -8.6071e-12, -3.4449e-14, 4.1464e-16, 0.0),
    9: (0.0, 1.6257e-07, 1.5118e-09, -2.122e-11, 1.6484e-13, -9.3704e-16, 2.2208e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.451, 5.55, 1.671),  # 1
    (63.617, 0.2, None),
    (32.995, 3.34, 1.7569),
    (21.544, 9.83, None),
    (0.0, 9.83, None),  # 5
    (-21.544, 3.34, 1.7569),
    (-32.995, 0.2, None),
    (-63.617, 5.55, 1.671),
    (-29.451, 279.944, None),  # 9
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

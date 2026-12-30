"""Projection television lens, 5 lenses, F/1.04, f = 104.79 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 947.94  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1595, -1.0005e-07, -2.3483e-11, 4.9764e-15, -2.5401e-18),
    2: (42.887, 2.1347e-07, -2.4012e-11, 6.8561e-15, -1.856e-18),
    3: (100.0, -2.9903e-07, -1.2852e-10, -3.5338e-14, 1.3955e-17),
    4: (-4.4996, 6.9215e-08, -1.0226e-10, -7.3473e-14, 2.5093e-17),
    7: (0.7944, -4.1548e-07, -9.0286e-10, 8.8047e-14, -1.283e-17),
    8: (2.2086, 1.2287e-07, -1.0055e-09, 2.3193e-13, -3.9247e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.014, 19.75, 1.49305),  # 1
    (362.247, 22.95, None),
    (-5000.0, 3.5, 1.59061),
    (142.304, 10.0, None),
    (93.69, 30.0, 1.59162),  # 5
    (-116.0, 7.1, None),
    (1380.0, 6.25, 1.49305),
    (1030.0, 42.75, None),
    (-56.0, 5.5, 1.62444),
    (0.0, 15.99, 1.41),  # 10
    (0.0, 7.0, 1.5423),
    (0.0, 0.0, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

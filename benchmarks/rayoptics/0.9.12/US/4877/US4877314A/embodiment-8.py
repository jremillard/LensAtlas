"""Endoscope objective, 6 elements, 1 mm, f/3.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.010137, -0.10189, 1.1959, -3.974, 0.00069975, -0.00013322, -1.5945e-05, 8.5493e-08, -1.655e-07, 1.6233e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.5304, 0.0979, 1.883),  # 1
    (0.0, 0.0139, None),
    (0.0, 0.6191, 1.883),
    (0.0, 0.0093, None),
    (-0.3808, 0.0231, 1.51633),  # 5
    (0.1626, 0.0293, None),
    (0.0, 0.0386, 1.883),
    (0.0, 0.2171, None),
    (0.0, 0.1249, 1.72916),
    (-0.2093, 0.0409, 1.84666),  # 10
    (-0.3084, 0.0116, None),
    (0.4202, 0.1534, 1.58913),
    (-0.2367, 0.0478, 1.84666),
    (-0.532, 0.0335, None),
    (0.0, 0.054, 1.51633),  # 15
    (0.0, 0.002361, None),  # 16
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
                coefs=[*terms],  # starts with r^2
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

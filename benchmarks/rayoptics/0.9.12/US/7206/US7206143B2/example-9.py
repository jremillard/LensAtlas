"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-34.3369, 0.0056088, -0.026842, -0.017679, 0.0),
    3: (0.0, -0.015983, -0.0041736, -0.0046832, 0.0),
    4: (-1.0931, 0.041808, -0.024778, 0.013685, 0.0),
    5: (0.0, 0.020876, -0.017603, 0.0033464, 0.0),
    6: (0.0, 0.013357, -0.0016133, -0.00083914, 0.0),
    7: (-1.8196, -0.0041349, 0.02014, -0.0031065, 0.0),
    8: (-3.1182, -0.014085, -0.002359, 0.00084456, -5.4657e-05),
    9: (-2.2781, -0.024102, 0.0015211, 1.6645e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (4.6785, 1.2146, 1.52542),
    (-1.8093, 0.3661, None),
    (-1.2152, 0.6, 1.58423),
    (-16.4106, 0.2, None),  # 5
    (12.9431, 0.85, 1.52542),
    (-3.641, 0.6191, None),
    (1.6611, 0.8002, 1.52542),
    (1.479, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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

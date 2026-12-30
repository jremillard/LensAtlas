"""Infrared lens, 4 elements, 2.962 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-6.5267, 0.15932, -0.17613, 0.1113, -0.19622, 0.21483, -0.24444),
    4: (-146.95, -0.035706, -0.15804, 0.11179, -0.46607, 0.61997, -0.3194),
    5: (1.7206, -0.044303, -0.72587, 0.93403, -0.29247, 0.92081, -0.88603),
    6: (-0.74764, 0.63123, -1.8345, 2.1178, -1.3417, 0.90257, -0.3499),
    7: (-14.421, 0.67506, -1.5336, 1.865, -1.9667, 1.4346, -0.43944),
    8: (-25.963, -0.15436, 0.28477, -0.32527, 0.084559, 0.056954, -0.025442),
    9: (-0.95152, -0.36503, 0.19124, -0.10483, 0.041103, -0.008528, 0.000687),
    10: (-0.79897, -0.32051, 0.12196, -0.042205, 0.008672, -0.000851, 1.1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.121, None),  # 1
    (0.0, -0.121, None),
    (1.679, 0.505, 1.6235),
    (7.786, 0.537, None),
    (-2.034, 0.321, 1.6235),  # 5
    (-2.137, 0.192, None),
    (-1.149, 0.506, 1.6235),
    (-1.714, 0.114, None),
    (0.94, 0.566, 1.6235),
    (1.008, 0.748, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.365, None),  # 12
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

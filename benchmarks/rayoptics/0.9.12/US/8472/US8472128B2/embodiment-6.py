"""Miniature camera lens, 6 elements, 3.32 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-20.0, -0.0602304, -0.101947, 0.211077, -0.323391, 0.185885, -0.0253315),
    2: (-9.35072, -0.0886542, -0.116243, 0.197227, -0.0753916, -0.0808674, 0.00999021),
    4: (-20.0, 0.0709871, -0.297448, 0.519817, -0.769377, 0.827201, -0.3883),
    5: (-3.62741, -0.047194, -0.0567199, -0.119014, 0.14832, -3.56196e-08, 0.0),
    6: (-2.44943, 0.0104494, 0.0237164, -0.0795636, 0.116708, -3.79679e-08, 0.0),
    7: (-7.03668, -0.0166084, 0.00753568, 0.0824025, -0.280714, 0.371524, -0.146766),
    8: (-1.0, -0.268206, -0.171626, 0.366557, -0.373879, 0.169579, -7.7134e-05),
    9: (-1.0, -0.208582, -0.0786278, 0.146042, -0.0562338, 0.0444843, -0.0162374),
    10: (10.7102, 0.0503493, 0.0584413, -0.214858, 0.298697, -0.174881, 0.038077),
    11: (-3.81664, -0.108684, 0.173512, -0.124636, 0.0651349, -0.0174623, 0.000779536),
    12: (-1.0, -0.0599344, -0.0474963, 0.0420968, -0.00710379, -0.002249, 0.000626314),
    13: (-6.29453, -0.0893447, 0.034098, -0.012523, 0.00298857, -0.000450979, 2.55932e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.4087, 0.764, 1.544),  # 1
    (-1.83118, -0.074, None),
    (0.0, 0.163, None),
    (4.9665, 0.25, 1.65),
    (1.9591, 0.1, None),  # 5
    (2.0639, 0.306, 1.544),
    (2.36233, 0.437, None),
    (-48.6398, 0.271, 1.65),
    (12.7788, 0.203, None),
    (-4.0978, 0.646, 1.544),  # 10
    (-0.78523, 0.117, None),
    (-43.1055, 0.486, 1.53),
    (0.84335, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.293, None),  # 15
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

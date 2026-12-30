"""Miniature camera lens, 3 elements, 2.07 mm, f/1.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0065, 0.029166, -1.7844, 11.548, -39.867, 75.632, -75.805, 31.079),
    3: (39.351, -0.14488, -0.28782, 1.4292, -3.6965, 4.3074, -2.3236, 0.50901),
    4: (-2.7047, -0.42205, -2.2668, 12.148, -24.604, 25.577, -12.949, 2.4123),
    5: (-0.87547, 0.12705, -1.0585, 3.9231, -6.0785, 5.0459, -2.1664, 0.3695),
    6: (-9.8976, 0.10006, -0.093173, 0.13504, -0.1287, 0.060469, -0.011509, 0.0),
    7: (-76.635, 0.03827, -0.03984, 0.077215, -0.055936, 0.014912, -0.0013913, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.005, None),  # 1
    (3.023, 0.56, 1.618),
    (-6.654, 0.527, None),
    (-0.447, 0.246, 1.618),
    (-0.836, 0.03, None),  # 5
    (0.959, 1.158, 1.618),
    (-14.641, 0.539, None),
    (0.0, 0.21, 1.508),
    (0.0, 0.5, None),  # 9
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

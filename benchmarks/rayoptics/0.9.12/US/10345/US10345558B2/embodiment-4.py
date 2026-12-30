"""Miniature camera lens, 6 elements, 4.083 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.083272, 0.010302, 0.026078, -0.031775, -0.012264, 0.08965, -0.056906, 0.0),
    3: (0.0, -0.012172, 0.15369, -0.1566, 0.025412, 0.049854, -0.050571, 0.0),
    4: (-29.769, -0.064239, 0.068919, 0.041798, -0.1699, 0.047504, -0.011305, 0.0),
    5: (-6.0871, -0.039581, -0.0047275, 0.15731, -0.29826, 0.17382, -0.03395, 0.0),
    6: (0.0, -0.029812, -0.053846, 0.0088898, 0.068404, -0.0014897, -0.010423, 0.0),
    7: (-9.6009, -0.023842, -0.061248, 0.023939, 0.00982, 0.031231, 0.0078761, 0.0),
    8: (0.0, -0.021116, -0.092821, 0.092083, -0.026503, 0.035576, 0.064177, -0.048024),
    9: (15.655, -0.19177, 0.028238, 0.03712, 0.031748, -0.010321, 0.0011771, 0.001913),
    10: (-12.792, -0.05369, -0.045205, 0.10349, -0.043923, 0.00017031, 0.0043734, -0.0025662),
    11: (-0.35088, 0.08276, -0.043724, 0.028658, 0.0092025, -0.0047598, -0.0036939, 0.0013153),
    12: (-2.5439, -0.18001, 0.091204, -0.065526, 0.03862, -0.012211, 0.0019056, -0.000117),
    13: (-1.683, -0.098264, 0.031293, -0.013448, 0.0044373, -0.0009111, 0.00010174, -4.6157e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.272, None),  # 1
    (1.832, 0.565, 1.535),
    (-16.041, 0.04, None),
    (2.638, 0.25, 1.636),
    (1.432, 0.337, None),  # 5
    (-8.173, 0.35, 1.535),
    (-2.265, 0.176, None),
    (-1.904, 0.25, 1.535),
    (-4.92, 0.221, None),
    (-1.823, 0.302, 1.636),  # 10
    (-1.888, 0.1, None),
    (2.044, 1.0, 1.535),
    (2.297, 0.293, None),
    (0.0, 0.21, 1.517),
    (0.0, 1.068, None),  # 15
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

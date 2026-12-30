"""Miniature camera lens, 6 elements, 3.64 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.3924, -0.0525, -0.020818, -0.00031008, -0.032839, 0.023271, 0.0, 0.0),
    2: (-20.0, -0.31855, 0.75068, -1.3334, 1.2896, -0.52782, 0.0, 0.0),
    4: (-13.01, -0.30303, 0.74216, -1.3891, 1.282, -0.57226, 0.0, 0.0),
    5: (-20.0, -0.22169, -0.044426, 0.013708, -0.26495, 0.43824, -0.20015, 0.0),
    6: (3.0, -0.14398, -0.14437, -0.023496, 0.27381, -0.26173, 0.15014, 0.0),
    7: (-20.0, -0.1283, -0.10957, 0.01936, 0.10559, -0.19418, 0.13708, 0.0),
    8: (-3.4437, -0.36403, 0.069955, 0.57268, -0.67681, 0.42769, -0.1193, 0.0),
    9: (1.8277, -0.34389, 0.32256, 0.0083909, -0.078808, 0.094618, -0.035334, 0.0),
    10: (-9.4987, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-9.7814, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.6904, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.068, 0.333, 1.544),  # 1
    (18.67, -0.013, None),
    (0.0, 0.058, None),
    (2.914, 0.339, 1.544),
    (5.018, 0.245, None),  # 5
    (18.235, 0.371, 1.535),
    (-5.697, 0.294, None),
    (-0.873, 0.25, 1.64),
    (-2.347, 0.03, None),
    (1.522, 0.35, 1.535),  # 10
    (4.156, 0.235, None),
    (1.683, 1.059, 1.535),
    (1.733, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.568, None),  # 15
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

"""Miniature camera lens, 6 elements, 3.61 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.61615, -0.00055162, 0.074296, -0.20535, 0.30192, -0.20689, 0.0, 0.0),
    3: (-30.0, -0.14878, 0.30871, -0.48054, 0.40417, -0.26017, 0.0, 0.0),
    4: (-12.929, -0.20174, 0.10398, -0.041525, -0.037385, -0.16619, 0.0, 0.0),
    5: (-7.7454, -0.15716, -0.071918, 0.11937, -0.15043, -0.24468, 0.21886, 0.0),
    6: (-27.826, -0.10808, -0.15425, 0.13556, -0.18761, -0.067316, 0.15329, 0.0),
    7: (-22.012, -0.2706, -0.030028, 0.021874, 0.10773, -0.12042, 0.052549, 0.0),
    8: (-4.7789, -0.277, -0.15822, 0.69041, -0.69497, 0.31684, -0.044129, 0.0),
    9: (0.15397, -0.13001, 0.053624, 0.18032, -0.21572, 0.099644, -0.012395, 0.0),
    10: (-6.6643, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (-1.4252, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-23.396, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.6647, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.181, None),  # 1
    (1.798, 0.397, 1.544),
    (3.816, 0.112, None),
    (1.88, 0.26, 1.544),
    (1.73, 0.188, None),  # 5
    (10.376, 0.515, 1.544),
    (-2.223, 0.188, None),
    (-0.904, 0.446, 1.64),
    (-2.168, 0.05, None),
    (1.248, 0.26, 1.544),  # 10
    (2.842, 0.756, None),
    (2.713, 0.415, 1.544),
    (1.443, 0.492, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.34, None),  # 15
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

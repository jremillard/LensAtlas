"""Miniature camera lens, 4 elements, 9.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.49  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.107, 0.00154, -0.000833, 0.00221, -0.00324, 0.00222, -0.000745, 8.06e-05, 1.55e-05, -3.59e-06),
    5: (31.0, 0.0142, -0.00304, -0.00701, 0.0187, -0.0185, 0.0128, -0.00617, 0.00161, -0.000164),
    6: (99.0, -0.0437, 0.0244, -0.00228, 0.000248, 0.000471, -0.000427, -0.000142, -2.62e-05, 3.81e-05),
    7: (0.0935, -0.0861, 0.0572, -0.00778, 0.00585, -0.00138, 0.00282, -0.00657, 0.00279, 9.36e-14),
    8: (76.2, 7.89e-05, -0.00208, 0.0272, -0.0167, 0.00439, 0.0, 0.0, 0.0, 0.0),
    9: (3.19, 0.0207, -0.0042, -0.00499, 0.0226, -0.00948, -0.00856, 0.00659, 2.03e-15, 1.11e-15),
    10: (1.09, -0.0166, -0.0096, 0.00446, 0.00616, -0.00513, 0.00176, 0.000333, 0.0, 0.0),
    11: (2.43, -0.0346, -0.00509, 0.0143, -0.0207, 0.0158, -0.00442, 2.48e-12, -2.91e-15, 1.77e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.618, 1.6349),  # 1
    (0.0, 1.618, 1.6349),
    (0.0, 1.1326, None),
    (2.509, 1.6106, 1.535),
    (-9.5162, 0.058, None),  # 5
    (-76.5761, 0.6294, 1.615),
    (1.9524, 0.4619, None),
    (13.3463, 0.95, 1.6714),
    (-9.8419, 0.1038, None),
    (5.3395, 0.95, 1.615),  # 10
    (3.7017, 3.4487, None),
    (0.0, 0.2427, 1.5441),
    (0.0, 1.07, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

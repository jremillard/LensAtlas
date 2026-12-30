"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.001, -0.015, 0.019, -0.017, 0.0),
    2: (0.0, -0.049, 0.136, -0.16, 0.052, 0.0),
    3: (0.0, -0.176, 0.351, -0.358, 0.147, -0.009),
    4: (0.0, -0.19, 0.294, -0.241, 0.087, 0.0),
    5: (0.0, -0.097, 0.045, -0.004, -0.013, 0.0),
    6: (0.0, -0.033, 0.041, -0.021, 0.001, 0.0),
    7: (0.0, -0.018, -0.001, 0.002, 0.001, 0.0),
    8: (0.0, -0.025, 0.003, -0.001, 0.0, 0.0),
    9: (-7.32, -0.047, 0.05, -0.033, 0.012, -0.002),
    10: (-3.645, -0.096, 0.063, -0.033, 0.011, -0.001),
    11: (0.0, -0.041, -0.003, 0.004, -0.001, 0.0),
    12: (-6.137, -0.043, 0.009, -0.002, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.945, 0.712, 1.546),  # 1
    (-11.133, 0.108, None),
    (5.393, 0.313, 1.639),
    (1.796, 0.355, None),
    (-192.752, 0.395, 1.5465),  # 5
    (-5.285, 0.115, None),
    (-5.196, 0.315, 1.5465),
    (-15.612, 0.323, None),
    (-2.895, 0.866, 1.5465),
    (-0.92, 0.1, None),  # 10
    (8.644, 0.575, 1.5465),
    (1.007, 0.355, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.85, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

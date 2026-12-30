"""Miniature camera lens, 4 elements, 3.02 mm, f/0.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6424, -0.03129, 0.05392, -0.0586, 0.04136, -0.01738, 0.00384, -0.00038),
    2: (-5.622, -0.036, 0.02173, 0.0128, -0.01129, 0.002, -9e-05, 0.0),
    3: (-2.107, -0.05234, -0.1265, 0.1054, -0.03825, 0.0096, -0.00171, 0.00014),
    4: (-0.1051, -0.00064, -0.1829, 0.08824, -0.00656, -0.00917, 0.00368, -0.00045),
    5: (92.09, 0.1682, -0.179, 0.1355, -0.07045, 0.02075, -0.00251, -2e-05),
    6: (-99.0, -0.1202, 0.04382, 0.1129, -0.143, 0.07327, -0.01783, 0.00169),
    7: (-0.6106, -0.09522, -0.01529, -0.00327, 0.00237, -0.0003, -1.1e-06, -9.6e-15),
    8: (-0.466, 0.04899, -0.1244, 0.05591, -0.01479, 0.00236, -0.00021, 1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0551, 0.7972, 1.5825),  # 1
    (2.0633, 0.276, None),
    (1.4325, 0.3778, 1.5354),
    (1.7861, 0.3659, None),
    (18.3677, 0.6934, 1.5354),  # 5
    (-4.1003, 0.1453, None),
    (1.2888, 0.4129, 1.5354),
    (1.6286, 0.5349, None),
    (0.0, 0.3051, 1.5084),
    (0.0, 0.7207, None),  # 10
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

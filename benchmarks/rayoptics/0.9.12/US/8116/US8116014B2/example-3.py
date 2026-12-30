"""Miniature camera lens, 4 elements, 4.446 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.94982, -0.005644, 0.03561, -0.03956, -0.02871, 0.1141, -0.09605, 0.008473, 0.006691),
    2: (-96.0, -0.000887, -0.09577, 0.01665, -0.04068, 0.02096, -0.05474, 0.1138, -0.04779),
    3: (-50.97, -0.02177, -0.02011, -0.1002, 0.09412, -0.08467, -0.02669, 0.1855, -0.08665),
    4: (-11.61, 0.03178, -0.08207, 0.2156, -0.1472, -0.05947, 0.05558, 0.08834, -0.05218),
    5: (8.981, -0.005115, -0.04239, 0.03183, 0.05488, -0.08082, -0.008089, 0.0534, -0.02267),
    6: (-49.18, -0.208, 0.01771, 0.08272, -0.02521, -0.014, 0.00526, 0.00759, -0.003225),
    7: (-91.0, -0.1891, -0.02846, -0.008073, 0.01878, 0.01145, -0.002529, -0.00126, 6.732e-05),
    8: (-9.124, -0.1004, 0.03012, -0.02578, 0.02373, -0.01471, 0.002159, 0.001422, -0.000437),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.897, 0.807, 1.531),  # 1
    (42.323, 0.102, None),
    (7.582, 0.479, 1.614),
    (3.172, 0.842, None),
    (-25.003, 0.726, 1.531),  # 5
    (-2.418, 0.626, None),
    (0.0, 0.49, 1.51),
    (1.616, 0.5, None),
    (0.0, 0.145, 1.516),
    (0.0, 0.291, None),  # 10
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

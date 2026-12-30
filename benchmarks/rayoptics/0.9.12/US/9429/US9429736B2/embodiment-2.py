"""Camera lens, 6 elements, 4.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.264, -0.008, 0.002, -0.011, -0.01, 0.034),
    2: (0.0, -0.073, 0.265, -0.513, 0.524, -0.26),
    3: (0.0, -0.17, 0.477, -0.793, 0.732, -0.309),
    4: (-0.359, -0.12, 0.376, -0.514, 0.4, -0.143),
    5: (-6.264, -0.122, 0.081, -0.053, -0.049, 0.0),
    6: (1.931, -0.196, 0.015, 0.026, -0.059, 0.0),
    7: (0.0, -0.193, -0.005, -0.143, 0.32, -0.207),
    8: (0.0, 0.008, -0.005, -0.09, 0.137, -0.05),
    9: (-3.133, 0.031, -0.035, -0.013, 0.047, -0.044),
    10: (-2.7, 0.01, -0.015, 0.015, -0.001, -0.006),
    11: (2.421, -0.214, 0.094, -0.024, 0.003, 0.0),
    12: (-6.412, -0.07, 0.025, -0.006, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5579, 0.524, 1.546),  # 1
    (52.8207, 0.1, None),
    (4.1293, 0.265, 1.639),
    (1.8117, 0.328, None),
    (31.2499, 0.468, 1.546),  # 5
    (19.7761, 0.152, None),
    (-18.8115, 0.468, 1.546),
    (-1.8607, 0.2, None),
    (-1.1485, 0.374, 1.641),
    (-1.4518, 0.379, None),  # 10
    (5.3377, 0.81, 1.546),
    (1.5809, 0.23, None),
    (0.0, 0.3, 1.519),
    (0.0, 0.3972, None),  # 14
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

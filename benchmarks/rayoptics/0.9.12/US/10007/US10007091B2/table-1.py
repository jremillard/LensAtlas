"""Miniature camera lens, 6 elements, 4.29 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.77963, 0.015045, 0.011639, -0.00371, 0.000258, 0.004086, -0.00067),
    3: (5.226127, -0.03827, 0.03041, 0.017873, -0.04854, 0.048415, -0.01774),
    4: (1.556924, -0.10167, 0.093473, -0.03026, -0.01649, 0.035453, -0.02007),
    5: (-1.13035, -0.03958, 0.065005, -0.03746, 0.040416, -0.02105, 0.003384),
    6: (0.268265, -0.02575, -0.05375, 0.030347, 0.021341, -0.06264, 0.030591),
    7: (-1.09192, -0.03321, -0.03457, -0.00246, 0.006557, -0.00526, 0.001493),
    8: (-0.2748, 0.055557, -0.10699, 0.090366, -0.03211, 0.008007, -0.00134),
    9: (0.0, -0.01, -0.03699, 0.038258, -0.00829, -0.00041, 0.000227),
    10: (-14.8217, -0.0549, 0.016496, -0.00305, 0.000327, -0.0004, 9.3e-05),
    11: (-0.73179, 0.071355, -0.03239, 0.013139, -0.00251, 0.000254, -1.6e-05),
    12: (0.0, -0.06215, 0.012503, -0.00058, -3.3e-05, 1.97e-06, 6.43e-08),
    13: (-9.4581, -0.03722, 0.007015, -0.00102, 9.09e-05, -4.9e-06, 1.31e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.304407, None),  # 1
    (2.035556, 0.445063, 1.666),
    (4.906115, 0.088751, None),
    (3.629075, 0.219358, 1.64),
    (2.406256, 0.403993, None),  # 5
    (14.355461, 0.615551, 1.544),
    (-6.029564, 0.535193, None),
    (-1.798168, 0.298438, 1.64),
    (-2.709254, 0.034174, None),
    (-21.837734, 0.62244, 1.535),  # 10
    (-1.680993, 0.679152, None),
    (-9.874585, 0.409935, 1.535),
    (2.00474, 0.23, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.705637, None),  # 15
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

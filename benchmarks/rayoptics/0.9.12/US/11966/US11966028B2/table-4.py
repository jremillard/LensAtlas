"""Miniature camera lens, 5 elements, 3.698 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.40713, -0.01544, 0.129098, -0.36539, 0.24211, 1.484939, -5.77427, 9.945184, -8.62706, 2.99846),
    2: (-188.733, -0.14845, 0.144098, 0.016345, -0.91754, -0.12966, 3.991556, 1.86152, -12.8428, 8.210556),
    3: (0.0, -0.12963, 0.482534, -1.03066, 0.390991, 1.271013, 0.465357, -2.30873, 0.258062, 0.69229),
    4: (7.019988, -0.01953, 0.23263, -0.41578, 0.699897, -1.23393, 0.235559, 5.405667, -9.6722, 5.230547),
    5: (0.47501, -0.17744, 0.077406, 0.225143, -1.40166, 2.85991, -1.88266, -2.19768, 4.20485, -1.9484),
    6: (0.0, -0.1652, 0.141139, -0.19426, 0.143606, -0.05893, 0.100532, -0.15161, 0.098592, -0.02364),
    7: (3.072917, -0.12507, 0.103008, -0.07234, 0.008033, -0.00936, 0.013568, 0.008022, -0.00887, 0.001696),
    8: (-0.56986, 0.052052, 0.027514, 0.003029, -0.00152, 6e-05, -0.0004, -6.8e-05, 0.000123, -2.1e-05),
    9: (-0.75059, 0.085556, -0.00565, 0.000214, 6.93e-05, -8.7e-06, -9.7e-07, 4.54e-07, -4.5e-08, 1.91e-09),
    10: (2.542262, -0.05489, 0.013786, -0.00327, 0.000358, -5e-06, -2.6e-06, -3.1e-07, 1.43e-07, -1e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.525599, 0.86016, 1.54),  # 1
    (12.58695, 0.029814, None),
    (13.75024, 0.214933, 1.67),
    (3.655783, 0.240806, None),
    (4.642287, 0.329654, 1.64),  # 5
    (4.711238, 0.331518, None),
    (-8.34898, 0.784346, 1.54),
    (-1.26053, 0.473649, None),
    (-1.3637, 0.371082, 1.53),
    (5.533682, 0.3, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.338933, None),  # 12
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

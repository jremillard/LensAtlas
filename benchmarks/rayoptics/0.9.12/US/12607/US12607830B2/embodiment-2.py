"""Camera lens, 7 elements, 3.03 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    3: (0.11576, 0.096925, -0.10929, 0.26691, -0.13791, 0.068892, 0.33302, 0.064784, -0.26452, -0.11676, 0.0),
    4: (-195.17, 0.11681, -0.010995, 0.028618, 0.10171, -0.19268, 0.32194, 0.032751, -0.3319, 0.25161, 0.058574),
    5: (6.9569, 0.038012, -0.043851, 0.019059, -0.010465, -3.9336e-05, 0.012667, -0.00099444, -0.0075031, 0.0076261, 0.0015693),
    6: (54878.0, 0.0059753, -0.038509, -0.0085156, 0.034369, -0.02525, -0.0044001, 0.03229, 0.0013568, -0.0037113, 0.0035423),
    7: (15.545, -0.096562, -0.042799, 0.059164, -0.031872, -0.012197, 0.026373, 0.0047272, -0.015539, 0.0074408, -0.0013103),
    8: (-7.6365, -0.052513, -0.017349, 0.063207, 0.063964, -0.1889, 0.13438, 0.067545, -0.18561, 0.11894, -0.024595),
    11: (-14.06, -0.88989, 1.9702, -4.5522, 4.3933, 1.7566, -7.3623, -1.6762, 16.732, -15.854, 4.4769),
    12: (-30.898, -1.018, 1.8341, -3.7882, 1.6879, 6.2301, -12.931, 8.8437, 2.3701, -6.4717, 2.6215),
    13: (-16.611, -3.3947, -2.2963, 30.304, -80.507, 40.146, 62.615, -32.542, 0.094186, 134.78, -393.8),
    14: (-6.9144, -4.1886, 8.2055, -6.272, -8.6872, 10.979, 6.7475, -12.286, 6.8693, -8.5292, 4.6949),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.702, 1.0, 1.804),  # 1
    (1.319, 0.929, None),
    (584.551, 0.268, 1.661),
    (-9.262, 0.238, None),
    (3.094, 0.273, 1.537),  # 5
    (197.78, 0.17, None),
    (5.863, 0.153, 1.661),
    (2.687, 0.12, None),
    (3.761, 0.763, 1.5891),
    (-2.19, 1.131, None),  # 10
    (5.2, 0.309, 1.661),
    (2.299, 0.414, None),
    (2.136, 0.858, 1.537),
    (1.867, 0.314, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.2, None),  # 16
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

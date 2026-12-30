"""Miniature camera lens, 6 elements, 3.821 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.087603, 0.0010251, 0.00050929, 0.054742, -0.24486, 0.60332, -0.84612, 0.69156, -0.30629, 0.057525),
    2: (5.6571, -0.035852, -0.0025346, 0.054786, -0.13106, 0.21466, -0.23039, 0.19008, -0.11467, 0.037759),
    3: (10.781, -0.21973, 0.074965, -0.1562, 0.75475, -1.6863, 2.187, -1.7497, 0.80795, -0.16615),
    4: (-12.212, -0.049209, -0.028476, -0.12723, 0.8594, -1.9772, 2.7628, -2.4428, 1.2509, -0.27855),
    5: (-81.785, 0.10524, -0.17178, 0.0059662, 0.45803, -1.3669, 2.3169, -2.3411, 1.298, -0.29803),
    6: (-54.035, -0.10909, 0.10517, -0.16651, 0.16847, -0.1922, 0.18411, -0.10938, 0.035411, -0.0040606),
    7: (-33.723, -0.15808, -0.034899, 0.2159, -0.54066, 0.87078, -0.96579, 0.66945, -0.24906, 0.037499),
    8: (-73.545, -0.088969, -0.22048, 0.54704, -0.88698, 1.0198, -0.81313, 0.416, -0.11978, 0.014598),
    9: (-88.799, 0.03863, -0.22587, 0.39628, -0.61283, 0.71412, -0.52883, 0.22973, -0.053649, 0.0052205),
    10: (-1.6062, 0.19193, -0.47367, 0.86611, -1.2307, 1.2134, -0.75358, 0.276, -0.054137, 0.0043768),
    11: (35.529, -1.0071, 0.27931, -0.02117, 0.01898, -0.011556, -0.0049813, 0.000491, 0.00194, 0.00070181),
    12: (-7.2124, -0.23506, 0.22839, -0.15848, 0.077864, -0.026764, 0.0061789, -0.00090166, 7.4527e-05, -2.6442e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.699, 0.673, 1.5467),  # 1
    (3.674, 0.289, None),
    (4.934, 0.23, 1.6686),
    (2.33, 0.084, None),
    (4.549, 0.51, 1.5467),  # 5
    (-16.172, 0.284, None),
    (3.915, 0.289, 1.6422),
    (4.511, 0.368, None),
    (15.414, 0.531, 1.5467),
    (-1.544, 0.29, None),  # 10
    (-11.978, 0.3, 1.5375),
    (1.143, 0.47, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.373, None),  # 14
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

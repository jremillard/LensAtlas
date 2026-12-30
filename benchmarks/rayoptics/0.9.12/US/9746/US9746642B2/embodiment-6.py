"""Miniature camera lens, 5 elements, 3.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4723, -0.016271, 0.023711, -0.18778, 0.17245, -0.020206, -0.13483),
    3: (-50.528, -0.018833, -0.08597, -0.025697, 0.018321, -0.049731, 0.047504),
    5: (-29.811, 0.019374, -0.029766, 0.0077593, 0.074576, -0.083451, -0.0082438),
    6: (34.477, -0.12616, -0.13662, 0.23398, 0.10879, 0.085921, -0.036852),
    7: (-30.072, -0.17594, -0.0016635, 0.046754, -0.016886, 0.10684, -0.012166),
    8: (-8.8694, -0.0084934, -0.093761, 0.021384, -0.00824, 0.0029535, -0.021143),
    9: (0.55726, 0.15202, -0.077547, 0.060668, -0.0096938, -0.011402, 0.009353),
    10: (-13.869, -0.11475, 0.015715, 0.0052165, -0.00091413, -0.00010545, 2.0735e-05),
    11: (-5.5851, -0.061531, 0.017717, -0.0048126, 0.00087227, -9.7381e-05, 5.0425e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (1.7047, 0.5851, 1.5441),
    (-5.9921, 0.0694, None),
    (0.0, 0.22, 1.6504),
    (3.2857, 0.2951, None),  # 5
    (-5.2722, 0.3728, 1.5441),
    (-2.1553, 0.2042, None),
    (-1.2306, 0.3506, 1.6504),
    (-1.6385, 0.4503, None),
    (1.8932, 0.8307, 1.5348),  # 10
    (1.246, 0.2918, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.6635, None),  # 13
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

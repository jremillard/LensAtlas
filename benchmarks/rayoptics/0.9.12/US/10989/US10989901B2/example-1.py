"""Miniature camera lens, 6 elements, 6.927 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.133989384, 1.09e-24, -4.27e-36, 1e-47, -1.35e-59, 1.03e-71, -4.13e-84, 6.79e-97),
    2: (0.998344246, 0.028863778, 7.08e-05, -0.00124, 0.000247, -2.28e-05, 1.05e-06, -1.92e-08),
    3: (0.297909075, 0.020509933, -0.00300168, 0.007410129, -0.004790544, 0.001506562, -0.000285241, 2.37e-05),
    4: (0.509997595, 0.019630518, 0.038792531, -0.198724478, 0.435476904, -0.491780491, 0.268401617, -0.053983113),
    5: (-6.685547374, 0.055022581, -0.287790834, 0.693412766, -1.004707565, 0.693934244, -0.219209737, 0.026051365),
    6: (0.87805276, -0.02306423, -0.137, 0.25, -0.149, 0.0423, -0.00589, 0.000324),
    7: (0.999999858, -0.09512504, -0.09512505, 0.050439683, -0.067098204, 0.060515193, -0.021416941, 0.002587362),
    8: (4.73488621, -1.05e-19, 2.44e-30, -3.58e-41, 3.27e-52, -1.81e-63, 5.54e-75, -7.14e-87),
    9: (-11.96617843, -0.166954516, 0.112622988, -0.028457272, 0.002553083, 0.00021226, -5.37e-05, 2.6e-06),
    10: (-27.08377426, -0.097017719, 0.035075267, -0.008279172, 0.001145081, -8.67e-05, 3.28e-06, -4.84e-08),
    11: (97.99999914, -7.3e-17, 5.98e-24, -1.98e-31, 2.98e-39, -2.07e-47, 6.58e-56, -7.79e-65),
    12: (-4.588713472, -1.78e-45, 2.94e-67, -1.33e-89, 3.14e-112, -4e-135, 2.59e-158, -6.67e-182),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.463946731, 0.964935, 1.536),  # 1
    (-8.646866285, 0.025, None),
    (959.5448645, 0.24, 1.667),
    (3.382933555, 0.529162, None),
    (19.42810857, 0.24, 1.546),  # 5
    (2.120926683, 0.09822, None),
    (5.182858293, 0.304685, 1.667),
    (5.674158832, 1.456298, None),
    (-2.264152779, 0.4, 1.536),
    (-13.32304852, 0.025, None),  # 10
    (-21.29550925, 0.6117, 1.667),
    (-4.210032884, 0.025, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.670179, None),  # 14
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

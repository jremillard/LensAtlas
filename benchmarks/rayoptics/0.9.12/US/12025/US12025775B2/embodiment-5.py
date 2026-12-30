"""Miniature camera lens, 6 elements, 2.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.2838, -0.017574, 0.33035, -2.9492, 11.04, -23.336, 24.989, -10.522),
    2: (-99.0, -0.081625, -0.25537, 0.90482, -2.3311, -2.009, 16.267, -16.322),
    4: (10.4816, -0.26423, -1.019, 5.6133, -23.102, 54.163, -72.204, 39.439),
    5: (-22.0515, 0.043667, -1.0278, 3.1098, -6.5571, 8.0865, -5.5926, 1.6),
    6: (65.1468, 0.17251, -0.62926, 1.3522, -1.9263, 1.5941, -0.67047, 0.10875),
    7: (-11.3318, -0.16741, -0.67333, 1.2506, -1.1062, 0.41943, 0.024434, -0.03608),
    8: (-2.669, -0.011269, 0.0057896, -0.20235, 0.27019, -0.24347, 0.11217, -0.018631),
    9: (-7.6163, 0.22415, -0.42546, 0.2704, -0.1287, 0.061007, -0.018561, 0.002251),
    10: (-7.1532, 0.13171, -0.19108, -0.17884, 0.3189, -0.16516, 0.037771, -0.003291),
    11: (-15.204, 0.24723, 0.11356, -0.46369, 0.36301, -0.13105, 0.023018, -0.0015918),
    12: (-0.7019, 0.060326, -0.087112, 0.11821, -0.058787, 0.013598, -0.0014486, 5.3399e-05),
    13: (-23.6449, 0.0094238, -0.055112, 0.030137, -0.0050002, -0.00045751, 0.00021785, -1.7383e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4334, 0.2897, 1.55),  # 1
    (8.5783, 0.0664, None),
    (0.0, 0.2857, None),
    (3.8555, 0.2038, 1.67),
    (2.9402, 0.0937, None),  # 5
    (-36.4859, 0.7661, 1.55),
    (-7.3504, 0.03, None),
    (1.1857, 0.2, 1.67),
    (1.1044, 0.128, None),
    (1.3205, 0.4114, 1.55),  # 10
    (-2.0118, 0.3926, None),
    (-1.763, 0.27, 1.67),
    (2.2104, 0.3011, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2, None),  # 15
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

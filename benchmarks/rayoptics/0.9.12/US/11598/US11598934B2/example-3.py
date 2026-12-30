"""Miniature camera lens, 7 elements, 6.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0341, -0.00085, 0.005819, -0.01097, 0.013712, -0.01098, 0.005646, -0.00181, 0.000329, -2.6142e-05),
    3: (4.5142, -0.0067, 5.47e-05, 0.020437, -0.03536, 0.031864, -0.01729, 0.005672, -0.00103, 7.9843e-05),
    4: (16.7345, -0.00875, 0.003939, 0.011375, -0.01941, 0.014815, -0.00585, 0.001096, -3.1e-05, -1.2422e-05),
    5: (2.8238, 0.000313, -0.0063, 0.034322, -0.07751, 0.10425, -0.0865, 0.043629, -0.01223, 0.0014678),
    6: (99.0, -0.01364, -0.0007, 0.00172, -0.01051, 0.021633, -0.02313, 0.014065, -0.00456, 0.00061403),
    7: (-99.0, -0.01389, 0.005891, -0.00667, 0.0069, -0.00212, -0.00126, 0.001721, -0.00069, 9.6779e-05),
    8: (-81.2473, -0.02542, 0.006175, -0.00685, 0.000489, 0.005967, -0.0062, 0.003003, -0.00071, 6.5751e-05),
    9: (99.0, -0.0281, 0.009743, -0.01351, 0.011947, -0.00826, 0.00404, -0.00127, 0.000227, -1.7256e-05),
    10: (-20.4879, -0.04677, 0.009667, 0.001496, -0.00387, 0.001533, -0.00019, -3.4e-05, 1.25e-05, -9.95e-07),
    11: (-29.1902, -0.05158, 0.008206, 0.001362, -0.00163, 0.00046, -4.8e-05, -5.1e-07, 4.12e-07, -2.0283e-08),
    12: (0.0445, -0.01051, -0.00746, 0.002309, -0.00056, 9.37e-05, -9.3e-06, 5.2e-07, -1.5e-08, 1.7775e-10),
    13: (-64.866, 0.024527, -0.01081, 0.001569, -4e-05, -2.2e-05, 3.83e-06, -3e-07, 1.2e-08, -1.9255e-10),
    14: (-1.0013, -0.02314, 0.002743, 0.000497, -0.00013, 1.22e-05, -6.4e-07, 1.96e-08, -3.3e-10, 2.3178e-12),
    15: (-41.0929, -0.01802, 0.001205, 0.000221, -6e-05, 6.2e-06, -3.5e-07, 1.15e-08, -2e-10, 1.5334e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7151, None),  # 1
    (2.3295, 0.9125, 1.55),
    (11.0849, 0.0331, None),
    (8.9971, 0.31, 1.68),
    (4.3726, 0.3615, None),  # 5
    (59.0376, 0.31, 1.68),
    (38.4232, 0.2371, None),
    (40.0039, 0.4718, 1.55),
    (-141.091, 0.5947, None),
    (11.0057, 0.47, 1.57),  # 10
    (7.2344, 0.4827, None),
    (4.4326, 0.7613, 1.55),
    (-36.2233, 0.871, None),
    (-3.9719, 0.68, 1.54),
    (6.5641, 0.2978, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4965, None),  # 17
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

"""Camera lens, 6 elements, 11.9 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.61, 0.0012, -9.595e-05, 6.236e-06, -3.756e-07, 1.425e-08, 0.0),
    2: (0.0, -0.000854, -4.1834e-05, 1.7561e-05, -1.3581e-06, 3.62e-08, 0.0),
    3: (-44.74554, 0.001193, -9.144e-05, 6.472e-06, -4.15e-07, -1.2525e-08, 0.0),
    4: (2.981823, 0.001234, -6.816e-05, -3.177e-06, 2.98e-08, 1.719e-09, 0.0),
    5: (0.0, -0.001038, -2.47e-05, 3.5952e-06, -2.063e-07, 3.568e-09, 0.0),
    6: (-10.5108, -0.00303, 0.0001286, -8.939e-06, 3.2e-07, -6.6e-09, 0.0),
    7: (-1.021439, -0.0009023, 4.1594e-05, -2.4416e-07, -6.682e-09, -8.021e-10, 0.0),
    8: (-5.519108, 0.002447086, -0.00012675082, 8.0085112e-06, -2.1787441e-07, 1.8467446e-09, 0.0),
    9: (-3.885656, 0.0003165, -0.0001261, 1.1283e-05, -6.9186e-07, 1.8303e-08, -1.866e-10),
    10: (-6.748573, -0.001632, -0.00014, 2.298e-05, -1.294e-06, 2.536e-08, -3.213e-11),
    11: (0.0, -0.0055, -0.000169, 4.7655e-05, -3.2e-06, 9.046e-08, -8.894e-10),
    12: (-7.198051, -0.00434, 0.0002174, -7.4581e-06, 1.324e-07, -1.03253e-09, 1.2604e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.538, 1.17, 1.85),  # 1
    (13.616, 0.64, None),
    (-37.808, 0.45, 1.61),
    (10.837, 0.2, None),
    (8.223, 2.89, 1.535),  # 5
    (-6.619, 0.1, None),
    (7.736, 1.37, 1.64),
    (4.735, 2.67, None),
    (-27.026, 2.44, 1.535),
    (-3.136, 0.27, None),  # 10
    (-93.453, 0.95, 1.535),
    (2.897, 1.05, None),
    (0.0, 0.3, 1.5233),
    (0.0, 0.4, None),
    (0.0, 0.5, 1.5167),  # 15
    (0.0, 1.2, None),  # 16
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

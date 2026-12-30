"""Miniature camera lens, 8 elements, 7.22 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (0.1691, -0.00171, 0.001307, -0.00141, 0.000763, -0.00025, 4.54e-05, 4.2e-06, 1.06e-07, 3.9902e-09),
    5: (23.4886, -0.00492, -0.01677, 0.017232, -0.00984, 0.00356, -0.00082, 0.000115, -8.8e-06, 2.733e-07),
    6: (-2.8222, 0.000275, -0.02119, 0.025411, -0.01649, 0.006832, -0.00183, 0.000307, -2.9e-05, 1.2079e-06),
    7: (2.2621, -0.00034, -0.00885, 0.012005, -0.00738, 0.002106, -3.4e-05, -0.00015, 4.08e-05, -3.3564e-06),
    8: (-0.302, -0.01121, -0.00662, 0.010296, -0.01083, 0.007154, -0.00303, 0.000776, -0.00011, 5.9861e-06),
    9: (2.6552, -0.00902, -0.00529, 0.008243, -0.00905, 0.006289, -0.00274, 0.000719, -0.0001, 5.8386e-06),
    10: (-93.5252, -0.01213, 0.009046, -0.01942, 0.020104, -0.01289, 0.005161, -0.00126, 0.00017, -9.7734e-06),
    11: (99.0, -0.01997, 0.013379, -0.0169, 0.012752, -0.00626, 0.001959, -0.00038, 4.02e-05, -1.8219e-06),
    12: (-0.8525, -0.04267, 0.011622, -0.00302, 0.000698, -0.00015, 2.26e-05, -2e-06, 1.04e-07, -2.3491e-09),
    13: (-12.479, -0.00896, -0.00498, 0.003163, -0.00091, 0.00015, -1.6e-05, 1.16e-06, -5.2e-08, 1.0362e-09),
    14: (-6.7685, 0.01155, -0.00395, 0.000307, -2e-05, -5.6e-06, 1.76e-06, -1.8e-07, 7.68e-09, -1.2664e-10),
    15: (-0.25, 0.036859, -0.00551, 0.00047, -0.00013, 2.79e-05, -2.9e-06, 1.54e-07, -4.2e-09, 4.5367e-11),
    16: (-0.445, -0.01771, 0.001845, -0.00012, 2.78e-05, -4e-06, 2.9e-07, -1.1e-08, 2.35e-10, -2.0176e-12),
    17: (-0.5168, -0.04409, 0.00918, -0.00166, 0.00021, -1.8e-05, 9.42e-07, -3.1e-08, 5.79e-10, 4.6267e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2, 1.52),  # 1
    (0.0, 1.3, None),
    (0.0, -1.0642, None),
    (2.9869, 1.4958, 1.55),
    (11.7395, 0.0729, None),  # 5
    (14.9469, 0.3, 1.67),
    (5.6044, 0.2276, None),
    (4.7651, 0.3394, 1.65),
    (5.462, 0.6509, None),
    (73.3809, 0.554, 1.55),  # 10
    (-53.7469, 0.6101, None),
    (3.7894, 0.4, 1.67),
    (3.2986, 0.5274, None),
    (9.1246, 0.7, 1.55),
    (-4.9777, 0.8084, None),  # 15
    (-7.748, 0.4998, 1.54),
    (3.6415, 0.2449, None),
    (0.0, 0.315, 1.52),
    (0.0, 0.754, None),  # 19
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

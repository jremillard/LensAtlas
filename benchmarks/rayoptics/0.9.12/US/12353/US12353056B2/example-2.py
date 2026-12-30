"""Camera lens, 7 elements, 4.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-2.24, 0.02, 0.08515, -0.458, 1.402, -2.529, 2.242, 0.5602, -4.221, 5.729, -4.385, 2.114, -0.6383, 0.1107, -0.008434),
    2: (-42.284, -0.0395, 0.3502, -2.933, 15.72, -56.55, 141.6, -252.6, 324.6, -300.9, 199.2, -91.77, 27.93, -5.047, 0.4098),
    3: (48.97, -0.0559, 0.5559, -5.608, 37.56, -167.0, 511.8, -1109.0, 1723.0, -1923.0, 1527.0, -841.1, 305.4, -65.67, 6.333),
    4: (13.917, 0.004921, -0.502, 6.363, -48.38, 244.3, -851.7, 2099.0, -3701.0, 4677.0, -4194.0, 2602.0, -1061.0, 255.2, -27.44),
    5: (0.0, 0.04373, -1.209, 13.32, -93.42, 439.1, -1436.0, 3346.0, -5619.0, 6806.0, -5885.0, 3537.0, -1401.0, 328.7, -34.51),
    6: (0.0, -0.03431, 0.1192, -1.101, 5.542, -17.8, 38.47, -57.28, 59.16, -41.77, 19.29, -5.266, 0.6444, 0.0, 0.0),
    7: (0.0, -0.03339, -0.7503, 7.422, -46.21, 192.6, -561.6, 1174.0, -1777.0, 1951.0, -1535.0, 844.1, -307.6, 66.77, -6.533),
    8: (0.0, -0.08198, 0.06763, -0.1952, 0.3983, -0.4968, -0.147, 1.787, -3.281, 3.244, -1.94, 0.6926, -0.1298, 0.006723, 0.0009094),
    9: (-30.646, -0.1689, -0.121, 0.9331, -2.211, 3.306, -3.597, 2.976, -1.862, 0.842, -0.255, 0.04558, -0.003602, 0.0, 0.0),
    10: (0.0, -0.213, -0.1861, 1.214, -3.253, 5.909, -7.74, 7.366, -5.081, 2.52, -0.8846, 0.2137, -0.03373, 0.003126, -0.0001289),
    11: (5.284, 0.0455, -0.1916, 0.3547, -0.5326, 0.6024, -0.5016, 0.3029, -0.1319, 0.04116, -0.009085, 0.00138, -0.0001369, 7.981e-06, -2.071e-07),
    12: (-6.548, 0.08559, -0.05162, -0.002929, 0.05305, -0.06718, 0.04578, -0.02011, 0.006084, -0.001302, 0.0001976, -2.092e-05, 1.478e-06, -6.3e-08, 1.235e-09),
    13: (0.0, -0.1912, 0.1034, -0.04934, 0.02278, -0.00818, 0.00208, -0.0003716, 4.707e-05, -4.232e-06, 2.672e-07, -1.149e-08, 3.166e-10, -4.931e-12, 3.163e-14),
    14: (-5.0, -0.1416, 0.09932, -0.05611, 0.02468, -0.008248, 0.002072, -0.0003899, 5.476e-05, -5.688e-06, 4.295e-07, -2.285e-08, 8.104e-10, -1.716e-11, 1.64e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0035, 0.6245, 1.544),  # 1
    (7.9396, 0.1, None),
    (12.3844, 0.22, 1.671),
    (5.0156, 0.1897, None),
    (15.9371, 0.3317, 1.535),  # 5
    (-12.9628, 0.3198, None),
    (-16.5044, 0.22, 1.671),
    (127.018, 0.3096, None),
    (5.8944, 0.22, 1.635),
    (3.8803, 0.328, None),  # 10
    (6.2741, 0.4233, 1.567),
    (-3.6294, 0.8348, None),
    (46.3653, 0.4, 1.544),
    (1.805, 0.1685, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.7, None),  # 16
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

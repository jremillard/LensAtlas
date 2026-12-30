"""Miniature camera lens, 6 elements, 2.92 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.16883, -0.025093, 1.954894, -11.310951, 34.871959, -63.330397, 68.101935, -40.204345, 10.059709),
    3: (0.0, -0.53768, 2.355644, -9.120138, 24.802521, -45.327891, 55.533425, -44.006145, 20.467785, -4.235641),
    4: (-6.83477, -0.277018, 2.207779, -9.247739, 24.641059, -43.721315, 51.317366, -38.317001, 16.456376, -3.08567),
    5: (-60.742668, 0.094008, -1.907383, 7.413528, -18.556775, 31.300432, -34.861801, 24.368027, -9.658497, 1.654932),
    6: (-4.028693, 0.02727, -1.438045, 4.326168, -8.190988, 12.04587, -12.826537, 8.720646, -3.282724, 0.513659),
    7: (-5.336053, 0.067509, -0.069674, -1.229503, 5.575564, -11.461776, 14.282074, -11.157295, 5.002858, -0.972556),
    8: (225.406284, -0.074986, 0.045053, 0.083256, -0.467455, 0.645852, -0.2647, 0.0, 0.0, 0.0),
    9: (92.639098, -0.093236, -0.102438, 0.80025, -2.350296, 4.021298, -4.424502, 3.109982, -1.225687, 0.2006),
    11: (-5.87366, -0.296708, 0.583599, -0.743778, 0.563065, -0.107014, -0.155326, 0.12594, -0.038495, 0.004431),
    12: (0.374685, -0.439902, 0.426314, -0.374229, 0.241175, -0.102357, 0.028256, -0.004959, 0.000505, -2.3e-05),
    13: (-4.326594, -0.168163, 0.134445, -0.079281, 0.031353, -0.008142, 0.001342, -0.000133, 7e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.08, None),  # 1
    (0.0, 0.25, 1.65038),
    (11.871, 0.025, None),
    (1.88, 0.684, 1.5441),
    (-3.397, 0.02, None),  # 5
    (2.229, 0.235, 1.65038),
    (1.345, 0.406, None),
    (-100.0, 0.288, 1.5348),
    (-15.605, 0.165, None),
    (-3.529, 0.545, 1.5348),  # 10
    (-0.995, 0.162, None),
    (2.748, 0.441, 1.5441),
    (0.755, 0.343, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.5, None),  # 15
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

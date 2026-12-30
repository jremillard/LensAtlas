"""Wide-angle lens, 7 elements, 2.16 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    5: (0.0, -0.0007733824, -4.332684e-05, -1.384279e-06, 3.239565e-07, -3.35306e-08, 1.898887e-09, -3.724777e-11, 0.0, 0.0, 0.0),
    6: (-0.204355, 0.0006855372, -4.29386e-05, -5.473096e-07, 8.884316e-07, -1.423036e-07, 1.243412e-08, -5.616649e-10, 1.070993e-11, 0.0, 0.0),
    10: (-0.331064, 0.004851198, 7.599377e-05, -0.0003918014, 0.00031273, -0.0001181815, 2.121725e-05, -1.453116e-06, 0.0, 0.0, 0.0),
    11: (4.58236, 0.03003814, -0.01418554, 0.005809671, -0.001664432, 0.0003256102, -3.713572e-05, 1.848594e-06, 0.0, 0.0, 0.0),
    12: (-6.99762, -0.03650234, 0.0177526, -0.01128643, 0.005521944, -0.001693996, 0.0002981983, -2.296792e-05, 0.0, 0.0, 0.0),
    13: (-0.054918, -0.08100161, 0.04427939, -0.03078004, 0.01833435, -0.008371359, 0.002741388, -0.0006022265, 8.005628e-05, -4.938773e-06, 0.0),
    14: (0.0, -0.01066564, 0.001550347, -0.0002766715, -0.0006735838, 0.0006280387, -0.0002659327, 5.655521e-05, -4.556922e-06, 0.0, 0.0),
    15: (0.0, -0.005082474, 0.000271962, -0.001536894, 0.002251251, -0.001981017, 0.001071438, -0.0003629559, 7.53691e-05, -8.784976e-06, 4.47258e-07),
    17: (0.0, -0.04047265, -2.476386e-05, 0.001627943, -0.0002824021, -0.0001616145, 0.0001130806, -3.151789e-05, 4.768326e-06, -3.827495e-07, 1.273309e-08),
    18: (0.0, -0.02809985, -0.0004263797, 0.0022464, -0.00104812, 0.000289541, -5.31394e-05, 6.543785e-06, -5.20697e-07, 2.420275e-08, -4.983275e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.2648, 1.0, 1.804),  # 1
    (6.1941, 4.063, None),
    (33.7025, 0.7, 1.729),
    (5.1919, 2.688, None),
    (-55.2886, 3.155, 1.587),  # 5
    (-7.3945, 0.1, None),
    (0.0, 7.414, 1.804),
    (0.0, 0.548, None),
    (0.0, -0.448, None),
    (3.4889, 1.115, 1.544),  # 10
    (-5.9629, 0.047, None),
    (6.1283, 0.443, 1.669),
    (2.1899, 0.463, None),
    (4.9979, 1.058, 1.544),
    (-8.0889, 0.1, None),  # 15
    (0.0, 2.032, None),
    (-11.3677, 0.55, 1.587),
    (8.1731, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.461, None),  # 20
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))

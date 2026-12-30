"""Miniature camera lens, 5 elements, 3.437 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.4191, 0.1295, -0.02895, -0.11269, 0.38578, -0.59751, 0.45806, -0.18315),
    2: (0.0, -0.064349, 0.18067, -0.23042, 0.15431, -0.82151, 1.3167, -0.63471),
    3: (0.0, -0.0097663, 0.46439, -1.0673, 1.3508, -1.2852, 1.0059, -0.37234),
    4: (171.43, -0.065832, 0.37855, -0.7977, 1.5813, -2.6814, 2.5496, -0.95584),
    5: (21.528, -0.41671, 0.15412, -0.12704, -0.33645, 0.75128, -0.1576, -0.21417),
    6: (-34.732, -0.30036, 0.096782, 0.12859, -0.26323, 0.26222, 0.073456, -0.10761),
    7: (17.568, -0.04233, -0.023339, 0.27348, -0.3088, 0.20072, -0.067597, 0.017929),
    8: (-1.6393, 0.024287, -0.063071, 0.15183, -0.09359, 0.024306, -0.0027843, 0.00010441),
    9: (0.0, -0.42356, 0.47222, -0.32814, 0.14082, -0.034905, 0.0045775, -0.00024612),
    10: (-10.307, -0.17857, 0.14458, -0.077704, 0.025548, -0.0050326, 0.00054269, -2.4233e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3863, 0.557, 1.5439),  # 1
    (10.06405, 0.066, None),
    (-9.83957, 0.24, 1.6614),
    (17.78592, 0.344, None),
    (9.02368, 0.235, 1.6614),  # 5
    (4.88827, 0.162, None),
    (-5.84815, 0.787, 1.5439),
    (-1.2896, 0.475, None),
    (194.68379, 0.36, 1.5439),
    (1.39173, 0.4, None),  # 10
    (0.0, 0.3, 1.5168),
    (0.0, 0.338, None),  # 12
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

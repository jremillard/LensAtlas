"""Miniature camera lens, 6 elements, 5.38 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.587185, -0.00604665, 0.00115411, -0.0050262, 0.00230444, 0.000553011, -0.00109054),
    3: (-1.0, -0.00839945, 0.021898, -0.0178245, 0.00256449, 0.0024326, -0.00154819),
    5: (-9.02493, -0.0757332, 0.0901139, -0.0487464, -6.5675e-05, 0.00951173, -0.00250178),
    6: (-2.67138, -0.0678386, 0.0900391, -0.04879, 0.00672578, 0.00500932, -0.00152297),
    7: (-1.0, -0.0563955, -0.00461324, -0.00371956, 0.00227756, -0.00115273, -0.000199208),
    8: (-1.0, -0.0465608, -0.0114612, 0.00098443, -0.00150061, 0.00150557, -0.000510483),
    9: (-0.654001, 0.0319951, -0.0286763, 0.00979246, 0.00144813, -0.000650917, 0.0),
    10: (0.683621, -0.0433871, 0.0332946, -0.0170888, 0.00569948, -0.000616016, 0.0),
    11: (-8.3927, -0.106806, 0.0577943, -0.0174618, 0.00152686, 0.000281114, -5.96364e-05),
    12: (-4.27775, -0.0382481, 0.013586, 0.00572007, -0.0035809, 0.000659095, -4.44476e-05),
    13: (-84.8439, -0.021843, 0.00497113, -0.000385486, 5.61579e-06, 6.26694e-07, -1.96345e-08),
    14: (-9.18727, -0.0322683, 0.00647969, -0.00103139, 9.63645e-05, -4.85608e-06, 1.06138e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3, None),  # 1
    (2.3317, 0.599, 1.544),
    (-100.0, 0.247, None),
    (0.0, -0.046, None),
    (4.3635, 0.257, 1.64),  # 5
    (2.13997, 0.644, None),
    (32.2321, 0.551, 1.544),
    (-13.2316, 0.625, None),
    (-1.99029, 0.31, 1.64),
    (-2.90974, 0.061, None),  # 10
    (-100.0, 0.604, 1.544),
    (-1.329, 0.406, None),
    (-6.4139, 0.353, 1.544),
    (1.8027, 0.5, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 1.103, None),  # 16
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

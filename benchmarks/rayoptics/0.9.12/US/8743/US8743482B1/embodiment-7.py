"""Miniature camera lens, 6 elements, 3.93 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.017777, -0.0055378, 0.022755, -0.053653, -0.0064636, 0.071448, -0.081454, 0.0),
    3: (2.5651, -0.039323, 0.0072467, -0.078343, -0.016917, 0.042921, -0.023617, 0.0),
    4: (-9.6913, -0.026633, 0.12884, -0.089929, -0.11774, 0.21528, -0.069862, 0.0),
    5: (3.0, 0.037936, 0.11367, 0.029376, -0.19857, 0.24028, -0.068907, 0.0),
    6: (0.13373, -0.14334, 0.021603, -0.0016836, -0.10185, 0.039449, 0.0036964, 0.0),
    7: (-30.0, -0.054874, -0.043615, -0.01956, -0.013977, 0.0074119, 0.00062646, 0.0),
    8: (-3.5889, -0.10518, -0.011659, 0.029215, -0.049359, -0.021883, 0.089444, -0.039025),
    9: (1.0809, -0.15821, 0.074805, -0.0068396, 0.020751, -0.0040874, -0.0022685, 0.00045246),
    10: (-6.1343, -0.14314, -0.13044, 0.20364, -0.056319, -0.013066, 0.0044874, 0.00038363),
    11: (-0.50872, 0.024066, -0.052926, 0.022224, 0.010836, -0.0024984, -0.0025175, 0.00067494),
    12: (-28.636, -0.1645, 0.073238, -0.042013, 0.020905, -0.0058668, 0.00085313, -5.0919e-05),
    13: (-6.0609, -0.058742, 0.025704, -0.0093153, 0.0023146, -0.00038229, 3.5575e-05, -1.3404e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.234, None),  # 1
    (1.559, 0.558, 1.544),
    (10.488, 0.269, None),
    (-2.157, 0.22, 1.64),
    (-7.685, 0.153, None),  # 5
    (3.931, 0.52, 1.544),
    (-5.153, 0.356, None),
    (-1.938, 0.408, 1.544),
    (-2.138, 0.242, None),
    (-1.287, 0.324, 1.632),  # 10
    (-1.619, 0.03, None),
    (2.416, 1.065, 1.544),
    (1.435, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.206, None),  # 15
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

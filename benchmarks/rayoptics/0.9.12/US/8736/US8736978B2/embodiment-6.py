"""Miniature camera lens, 5 elements, 4.15 mm, f/2.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.052691, -0.00052216, 0.033366, -0.051509, -0.012383, 0.099599, -0.077512, 0.0),
    3: (-11.534, -0.07699, 0.11069, -0.083833, -0.013706, 0.042875, -0.036527, 0.0),
    4: (-30.508, -0.10736, 0.11952, 0.025596, -0.13525, 0.044865, 0.015158, 0.0),
    5: (-7.6861, 0.00087491, 0.047464, 0.14629, -0.24368, 0.15329, -0.024257, 0.0),
    6: (-90.0, -0.10193, -0.038009, 0.0027892, 0.0028242, 0.020743, 0.061198, -0.04847),
    7: (2.7898, -0.037301, -0.046685, 0.018609, 0.033412, -0.0026622, 0.0011122, 0.0),
    8: (-3.5733, -0.072072, -0.016007, 0.12204, -0.047327, -0.007244, 0.0027367, 0.00046012),
    9: (-0.73498, 0.10941, -0.035056, 0.022585, 0.0098266, -0.003217, -0.0026736, 0.00076214),
    10: (-22.235, -0.10898, 0.065631, -0.041963, 0.021065, -0.0058801, 0.00082522, -4.6114e-05),
    11: (-10.04, -0.048457, 0.019104, -0.0078145, 0.0021898, -0.00038398, 3.8102e-05, -1.5997e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.295, None),  # 1
    (1.596, 0.499, 1.544),
    (8.279, 0.139, None),
    (2.968, 0.24, 1.64),
    (1.685, 0.423, None),  # 5
    (-99.958, 0.349, 1.544),
    (-3.012, 0.474, None),
    (-0.8, 0.376, 1.64),
    (-1.134, 0.03, None),
    (2.267, 1.273, 1.544),  # 10
    (2.27, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.382, None),  # 13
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

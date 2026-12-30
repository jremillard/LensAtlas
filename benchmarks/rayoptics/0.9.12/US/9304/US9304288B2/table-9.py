"""Miniature camera lens, 5 elements, 3.99 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.064499, -0.00093821, -0.0042203, -0.00042463, 0.0, 0.0),
    3: (0.0, -0.010335, -0.0095764, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.025198, -0.0037425, 0.0035455, -0.0027334, 0.0, 0.0),
    5: (0.0, -0.08402, -0.014339, 0.0070059, -0.0072815, 0.0, 0.0),
    6: (0.0, 0.003815, -0.016258, 0.011113, -0.0039473, 0.0, 0.0),
    7: (0.0, -0.017439, -0.015577, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.022402, 0.0057969, -0.043128, 0.028025, -0.010223, 0.0),
    9: (-5.7658, -0.032961, 0.054978, -0.026799, 0.0062984, -0.00062531, 0.0),
    10: (0.0, -0.088498, 0.028903, -0.003571, 0.00013307, -8.3141e-06, 0.0),
    11: (-5.4602, -0.063348, 0.026823, -0.0084636, 0.0016536, -0.00016991, 6.7061e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-2000.0, 0.678, 1.544),
    (-2.522, 0.04, None),
    (2.867, 0.4, 1.651),
    (1.524, 0.203, None),  # 5
    (2.533, 0.83, 1.544),
    (6.701, 0.681, None),
    (-5.754, 0.751, 1.544),
    (-0.983, 0.041, None),
    (4.978, 0.5, 1.544),  # 10
    (0.829, 0.426, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.84, None),  # 13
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

"""Wide-angle lens, 6 elements, 3.514 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.93217, 0.014109, -0.01178, 0.0061443, -0.0016431, 0.00015857, 3.8996e-05, -1.6151e-05, 2.3115e-06, -1.2433e-07),
    4: (-36.1432, 0.044596, -0.084178, 0.090808, -0.064174, 0.031395, -0.01032, 0.0021484, -0.00025539, 1.3246e-05),
    5: (-2.93907, 0.04745, -0.082506, 0.092813, -0.071563, 0.03819, -0.013645, 0.0031002, -0.00040746, 2.3799e-05),
    6: (-16.6167, 0.011635, -0.0051408, 0.0046681, -0.0054564, 0.0050793, -0.0028617, 0.00092994, -0.00016491, 1.2504e-05),
    7: (-5.02245, 0.01986, -0.0011572, -0.0058302, 0.0068269, -0.0053174, 0.002304, -0.00050063, 3.5524e-05, 2.364e-06),
    8: (-4.39471, -0.12655, 0.17769, -0.17845, 0.12004, -0.05437, 0.016041, -0.0029088, 0.00028879, -1.1525e-05),
    9: (-0.0867966, -0.16428, 0.23032, -0.22296, 0.1554, -0.075132, 0.024308, -0.0049975, 0.00059303, -3.1221e-05),
    10: (-25.4243, -0.076834, 0.070538, -0.048772, 0.027019, -0.010576, 0.0028164, -0.0004851, 4.8816e-05, -2.1933e-06),
    11: (-8.66425, -0.017308, 0.0031286, -0.00093326, 0.00021302, -3.0784e-05, 2.8096e-06, -1.5788e-07, 5.1623e-09, -7.834e-11),
    12: (5.71407, -0.019033, 0.0033386, -0.0011277, 0.0002361, -3.0407e-05, 2.4412e-06, -1.1909e-07, 3.1784e-09, -3.4782e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.298, 1.574, 1.6936),  # 1
    (3.393, 1.982, None),
    (-1.837, 0.779, 1.5444),
    (-4.231, 0.094, None),
    (4.898, 1.126, 1.8017),  # 5
    (-7.684, 0.985, None),
    (6.557, 1.693, 1.5444),
    (-2.712, 0.201, None),
    (-3.171, 1.093, 1.67),
    (24.785, 1.438, None),  # 10
    (3.851, 2.096, 1.5444),
    (9.638, 0.44, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.568, None),  # 14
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

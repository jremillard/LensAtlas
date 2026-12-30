"""Miniature camera lens, 6 elements, 2.536 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-37.813, 0.023645, -0.004495, 0.00063667, -5.9081e-05, 3.3107e-06, -1.0096e-07, 1.2796e-09, 0.0, 0.0),
    2: (0.16461, 0.10497, -0.056862, 0.054212, -0.019687, -0.010245, 0.014353, -0.0059919, 0.0010872, -7.3057e-05),
    3: (-41.653, -0.074569, 0.031986, -0.55652, 2.4891, -5.9336, 5.2211, 5.3193, -13.533, 6.7391),
    4: (26.309, -0.18072, 0.14124, -0.36671, 0.82057, -1.2399, 1.2653, -0.83332, 0.31908, -0.053089),
    5: (-9.7208, -0.099204, 0.083477, -0.14393, 0.17559, -0.12279, 0.052614, -0.013765, 0.0020271, -0.00012936),
    6: (-5.2695, -0.064867, 0.1232, -0.26339, 0.27365, -0.17342, 0.071671, -0.019125, 0.0029995, -0.00020657),
    7: (-24.986, -0.067986, 0.081991, -0.16398, 0.13411, -0.055804, 0.011843, -0.00094335, -0.00015084, 4.0758e-05),
    8: (-9.6907, -0.084091, 0.13658, -0.19534, 0.14959, -0.064763, 0.016629, -0.0025153, 0.00020733, -7.1884e-06),
    9: (-7.4349, -0.12538, 0.19315, -0.1953, 0.119, -0.045027, 0.01079, -0.0016025, 0.00013484, -4.9134e-06),
    10: (-36.224, -0.076683, 0.082891, -0.053779, 0.023013, -0.0068818, 0.0014105, -0.0001851, 1.3713e-05, -4.2922e-07),
    11: (-9.6878, -0.0090386, -0.12204, 0.086133, -0.029438, 0.0059352, -0.00073041, 5.2662e-05, -1.9541e-06, 2.5927e-08),
    12: (-0.94706, -0.16967, 0.028407, 0.0020783, -0.0018576, 0.00037145, -3.9133e-05, 2.3461e-06, -7.5411e-08, 1.0111e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.236, 0.842, 1.6068),  # 1
    (5.725, 1.476, None),
    (22.342, 0.985, 1.5447),
    (-6.377, 0.18, None),
    (4.267, 1.111, 1.5487),  # 5
    (-4.255, 0.04, None),
    (3.905, 0.314, 1.67),
    (1.948, 0.146, None),
    (1.847, 0.665, 1.534),
    (5.765, 1.628, None),  # 10
    (1.773, 0.33, 1.64),
    (1.436, 0.28, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.657, None),  # 14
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

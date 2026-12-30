"""Phone camera lens, 4 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-24.0, -0.04458, 0.052449, -0.47809, 0.795715, -1.41644, 1.328952),
    3: (-0.16, -0.11605, 0.081912, -0.20224, 0.301394, -0.24177, 0.019823),
    4: (-106.0, 0.033189, -0.04049, 0.10122, 0.005141, -0.04308, -0.00956),
    5: (0.04, -0.03956, -0.01768, 0.069187, -0.04504, 0.058038, -0.0456),
    6: (-4.8, -0.1605, 0.13024, 0.021009, -0.04462, 0.016977, -0.00028),
    7: (-2.9, -0.12311, 0.073594, 0.008079, 0.009181, -0.00369, -0.00111),
    8: (-9.5, -0.08519, 0.031995, -0.00626, -0.00052, 0.000431, -4.76e-05),
    9: (-7.0, -0.07875, 0.028392, -0.00941, 0.001919, -0.00024, 1.28e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.02, None),  # 1
    (3.22, 0.7, 1.515),
    (-2.13, 0.05, None),
    (4.6, 0.4, 1.632),
    (1.73, 0.75, None),  # 5
    (-1.03, 0.49, 1.525),
    (-0.89, 0.06, None),
    (1.79, 0.56, 1.525),
    (1.1, 0.63, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.9378385, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

"""Projection lens, 4 elements, 9.788 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.49  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.10322, 0.0042786, 5.2221e-05, -3.3462e-06, 6.404e-07, 3.655e-09),
    2: (0.021622, 0.0047757, -0.00013994, 1.6883e-05, -1.1131e-06, 4.6044e-08),
    6: (2.851412, -0.00066591, -0.00066794, 8.9464e-05, -5.1307e-06, 1.0167e-08),
    7: (-0.02162809, -0.0092097, -0.00064783, 1.9084e-05, 8.4116e-06, -2.8232e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.776516, 3.482329, 1.525279),  # 1
    (-4.446563, 0.1, None),
    (0.0, 0.1, None),
    (6.00666, 2.598185, 1.772626),
    (-25.4669, 0.1, None),  # 5
    (10.35014, 0.960749, 1.631919),
    (2.713581, 7.12426, None),
    (7.651979, 3.166515, 1.601346),
    (100.0, 0.390549, None),
    (0.0, 0.4, 1.508469),  # 10
    (0.0, 0.306, None),  # 11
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

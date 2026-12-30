"""Miniature camera lens, 3 elements, 5.013 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.8408, -0.0684156, -0.0621333, 0.0107211, -0.0907655, 0.0135421, 0.117743, -0.168189),
    3: (1.33811, -0.0270276, -0.0135115, -0.00919301, 0.0144867, -0.00170906, -0.00642628, 0.00230094),
    4: (-0.870576, 0.131794, -0.0489178, -0.0457772, 0.171945, -0.190392, 0.0995169, -0.0201315),
    5: (3.44373, 0.0175876, 0.0153343, 0.0102894, -0.00670791, -0.000217982, 0.000916302, -0.000174721),
    6: (-8.44035, -0.00694865, 0.00029841, 0.000278163, -6.31408e-05, 4.89103e-06, -9.36535e-08, -2.19446e-08),
    7: (-3.42779, -0.0179099, 0.0023641, -0.000519999, 5.68945e-05, -2.98338e-06, 1.42863e-07, -1.05161e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, None),  # 1
    (4.89911, 1.152, 1.60602),
    (-2.08542, 0.6618, None),
    (-0.95475, 0.987, 1.58387),
    (-4.51679, 0.3675, None),  # 5
    (2.23064, 2.1594, 1.53116),
    (6.60981, 0.3, None),
    (0.0, 0.43, 1.51633),
    (0.0, 1.004804, None),  # 9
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

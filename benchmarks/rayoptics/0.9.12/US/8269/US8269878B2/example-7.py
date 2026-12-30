"""Miniature camera lens, 5 elements, 5.68 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.23047, 8.9763e-05, 0.0017308, -0.0016946, 0.0010607, -0.00031325, 4.9546e-05, -2.356e-06),
    2: (-29.994, 0.0098771, 0.0011567, -0.00091467, 0.00021042, -0.00013949, 5.7385e-05, -2.097e-06),
    4: (6.2552, -0.040944, 0.016012, -0.0090175, 0.0025719, -0.00030065, -6.4825e-05, 0.0),
    5: (-4.0017, -0.002233, 0.012835, -0.009479, 0.0052031, -0.001152, 1.1035e-05, 0.0),
    6: (32.0, -0.051804, -0.011134, 0.0026388, -0.0015859, 0.00041871, 0.00056801, 0.0),
    7: (23.502, -0.027913, -0.0018212, -0.00046301, 0.00080285, 0.00020144, -3.6715e-05, 0.0),
    8: (-13.644, 0.010267, 0.0016826, -0.00010129, -7.8692e-05, 5.775e-06, -1.049e-06, 0.0),
    9: (-4.0404, -0.039458, 0.01363, -0.0026403, 0.00035834, -1.4324e-05, -1.791e-06, 0.0),
    10: (-24.851, -0.042443, 0.0095223, -0.00053673, -0.00019538, 3.7876e-05, -2.048e-06, 0.0),
    11: (-8.0235, -0.031123, 0.0064172, -0.00097433, 8.3458e-05, -4.354e-06, 1.15e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.342, 1.06, 1.5447),  # 1
    (-58.079, 0.01, None),
    (0.0, 0.07, None),
    (4.677, 0.39, 1.632),
    (2.229, 0.82, None),  # 5
    (-7.86, 0.4, 1.632),
    (-9.548, 0.05, None),
    (-8.402, 1.85, 1.5447),
    (-1.529, 0.47, None),
    (-16.141, 0.56, 1.5447),  # 10
    (1.875, 0.6, None),
    (0.0, 0.15, 1.5163),
    (0.0, 0.81, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

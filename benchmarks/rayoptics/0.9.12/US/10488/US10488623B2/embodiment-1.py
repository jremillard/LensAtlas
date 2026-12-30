"""Miniature camera lens, 7 elements, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.32793, -0.0018805, 0.038838, -0.09523, 0.17241, -0.1763, 0.096983, -0.022008),
    2: (12.495, -0.14775, 0.13133, -0.010951, -0.18641, 0.2253, -0.11599, 0.020105),
    3: (13.924, -0.25384, 0.24581, -0.033413, -0.29937, 0.30946, -0.10419, -0.002236),
    4: (6.8725, -0.16186, 0.14051, -0.03305, -0.054738, -0.35763, 0.64996, -0.32521),
    5: (52.241, -0.066213, -0.024761, 0.31087, -1.387, 2.5138, -2.2095, 0.77982),
    6: (0.0, -0.032121, -0.028589, -7.7874e-05, 0.0033469, -0.001521, 0.0015894, 0.0028286),
    7: (0.0, -0.016325, -0.0019405, -0.00097308, 0.00071781, -0.0011756, -0.00043459, 0.0012917),
    8: (-63.078, -0.096519, 0.12003, -0.1505, 0.0071522, 0.16552, -0.16045, 0.04907),
    9: (9.8582, -0.30738, 0.29396, -0.37219, 0.31579, -0.25702, 0.14631, -0.04026),
    10: (-103.15, -0.23959, 0.020022, 0.20164, -0.33316, 0.26571, -0.10274, 0.014871),
    11: (46.457, -0.010356, -0.1143, 0.14057, -0.12334, 0.064124, -0.017233, 0.0018),
    12: (-44.066, 0.060279, -0.005411, -0.047382, 0.029633, -0.0080035, 0.0010675, -5.4546e-05),
    13: (2.1428, -0.24131, 0.19573, -0.089281, 0.025468, -0.0043217, 0.00039603, -1.5024e-05),
    14: (-13.404, -0.14995, 0.097836, -0.0461, 0.012949, -0.0021029, 0.00018207, -6.4116e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.616, 0.636, 1.5435),  # 1
    (4.383, 0.085, None),
    (4.219, 0.196, 1.6614),
    (2.793, 0.212, None),
    (7.664, 0.243, 1.5435),  # 5
    (-12.326, 0.079, None),
    (-9.288, 0.557, 1.8236),
    (-9.062, 0.3, None),
    (4.035, 0.286, 1.6355),
    (4.272, 0.216, None),  # 10
    (-10.25, 0.17, 1.847),
    (-3.562, 0.496, None),
    (-7.178071571, 0.295, 1.5348),
    (1.803667597, 0.3, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.36, None),  # 16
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

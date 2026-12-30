"""Camera lens, 10 elements, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.140438, -5.3398e-05, -2.8245e-06, 7.4115e-08, -1.2117e-09),
    2: (0.967334, 4.0655e-05, 1.6104e-06, -1.4926e-08, 8.4682e-09),
    3: (-0.354549, -6.3171e-05, -3.3197e-06, 3.2581e-08, 1.8602e-09),
    4: (-0.62062, 4.9612e-06, -8.1524e-07, -1.2664e-07, -1.2452e-08),
    5: (-1.0, 2.7678e-05, 3.6794e-07, -1.4822e-07, -1.933e-08),
    6: (-1.0, -8.4747e-05, -3.5074e-06, 6.4683e-08, 6.231e-08),
    7: (1.0, 0.00018391, 1.1398e-05, 2.4418e-07, -2.6398e-08),
    8: (-1.0, -9.7608e-05, -1.3348e-05, -8.2953e-07, -8.3749e-08),
    9: (-1.0, -0.00016383, -1.2789e-05, -6.7266e-07, 2.0837e-07),
    10: (1.0, 0.00023757, 8.7349e-06, -4.4257e-07, -6.6631e-07),
    11: (-1.0, -0.00048451, -4.5945e-05, -5.8895e-06, -3.6879e-07),
    12: (0.117151, 0.00014622, -4.984e-05, 2.6938e-07, 2.3812e-07),
    13: (0.389771, 0.0011832, 0.0002098, 1.1224e-05, 4.0772e-06),
    14: (1.0, 2.0368e-05, -4.3128e-05, -1.5825e-05, -1.367e-05),
    15: (-1.0, -0.0014885, -0.00030143, -7.7757e-05, -1.1494e-05),
    16: (1.0, 0.0037248, 0.00032019, -1.8713e-06, 1.075e-05),
    17: (-1.0, 0.0026151, 0.00012277, 0.00010015, -7.7799e-05),
    18: (1.0, 0.0026225, 0.00055522, 7.3457e-05, -6.9988e-05),
    19: (-1.0, -0.0052442, 0.00046521, 6.9692e-05, -6.5974e-06),
    20: (-1.0, -0.0055986, 0.00033007, 3.2296e-05, -1.4471e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.59896, 1.5, 1.5348),  # 1
    (31.43826, 0.2, None),
    (12.33246, 0.905, 1.5348),
    (-49.03059, 0.255, None),
    (-79.19932, 0.4, 1.605394),  # 5
    (12.80874, 0.351, None),
    (15.7591, 0.6, 1.65038),
    (21.96386, 0.294, None),
    (66.96798, 0.45, 1.591094),
    (13.91766, 0.275, None),  # 10
    (18.11656, 0.4, 1.586994),
    (4.43677, 0.383, None),
    (3.78744, 1.027, 1.5348),
    (16.1883, 0.405, None),
    (46.25496, 0.4, 1.581565),  # 15
    (10.47855, 2.208, None),
    (-15.04802, 0.5, 1.5441),
    (9.40455, 2.265, None),
    (77.84431, 0.868, 1.65038),
    (-13.31457, 4.1, None),  # 20
    (0.0, 0.11, 1.5168),
    (0.0, 0.4, None),  # 22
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))

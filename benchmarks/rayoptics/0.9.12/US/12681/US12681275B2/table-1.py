"""Wide-angle lens, 6 elements, 2.969 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.45744, 0.014239, -0.010952, 0.0054679, -0.001401, 0.00013811, 3.3579e-05, -1.4825e-05, 2.2472e-06, -1.2875e-07),
    4: (-97.4434, 0.044295, -0.08464, 0.091301, -0.064061, 0.031159, -0.010234, 0.0021603, -0.00026511, 1.4433e-05),
    5: (-2.77369, 0.051139, -0.083074, 0.093043, -0.071574, 0.03815, -0.013631, 0.0031061, -0.00040806, 2.3526e-05),
    6: (-16.3076, 0.010108, -0.0046551, 0.0040006, -0.004819, 0.0044934, -0.0026138, 0.00092651, -0.00018421, 1.562e-05),
    7: (-6.997, 0.017713, -0.0050541, -0.0028593, 0.0057255, -0.0054222, 0.0025185, -0.00057394, 3.6162e-05, 4.7123e-06),
    8: (-4.6714, -0.12726, 0.17761, -0.17948, 0.12059, -0.054555, 0.016127, -0.0029326, 0.00029008, -1.1392e-05),
    9: (0.176961, -0.16311, 0.23127, -0.22427, 0.15612, -0.075072, 0.024238, -0.0049863, 0.00058894, -3.0336e-05),
    10: (-87.841, -0.076566, 0.070224, -0.048714, 0.026996, -0.010577, 0.0028111, -0.0004807, 4.7603e-05, -2.075e-06),
    11: (-3.75929, -0.012394, 0.003134, -0.00090663, 0.00020577, -3.0297e-05, 2.8244e-06, -1.6137e-07, 5.151e-09, -7.0365e-11),
    12: (7.60413, -0.012651, 0.0033855, -0.0011179, 0.00023603, -3.0407e-05, 2.4351e-06, -1.1859e-07, 3.2095e-09, -3.6999e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.924, 0.639, 1.6936),  # 1
    (2.369, 2.509, None),
    (-2.108, 0.683, 1.5444),
    (-6.376, 0.09, None),
    (5.335, 1.037, 1.8017),  # 5
    (-6.838, 1.271, None),
    (5.691, 1.913, 1.5444),
    (-2.386, 0.149, None),
    (-3.012, 0.791, 1.67),
    (40.802, 2.129, None),  # 10
    (4.303, 2.087, 1.5444),
    (17.911, 0.457, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.756, None),  # 14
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

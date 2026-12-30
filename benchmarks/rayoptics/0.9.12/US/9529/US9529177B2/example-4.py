"""Miniature camera lens, 5 elements, 3.92 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (0.3256719, 0.0099124578, -0.58404949, 1.7769797, -2.6400193, 0.73580707, 2.1091211, -2.3664605, 0.70663932, -0.045347787),
    3: (-4.9053459, -0.075717832, -0.32105028, 0.91489087, -1.457562, -0.4806196, 4.7426552, -6.211841, 3.414857, -0.7231489),
    4: (11.649385, -0.036344584, 1.7870334, -5.8760299, 8.8465748, -6.154722, -0.30428948, 4.5381376, -3.5008754, 0.88952159),
    5: (-11.000009, 0.14345379, 1.1705076, -5.2641355, 12.664993, -19.411142, 18.985634, -11.403541, 4.096321, -0.76611785),
    6: (-1.42123804, -0.12603436, 1.0866521, -2.3051618, 2.971757, -2.2364469, 0.80153599, 0.063909731, -0.12072863, 0.0046889356),
    7: (-5.4800336, -0.78924749, 2.2349144, -3.1571499, 2.8237182, -1.4196678, 0.067721117, 0.44627562, -0.2577539, 0.03837213),
    8: (1.5088378, 0.22956737, -0.17153483, 0.052378229, -0.29391561, 0.43668994, -0.21877403, 0.020449915, 0.0075227574, -0.0010202783),
    9: (-7.2504606, -0.20935998, -0.059273396, 0.80142551, -1.1476997, 0.70536763, -0.11846172, -0.079126616, 0.038433951, -0.00412455),
    10: (-3.2402741, -0.004099701, -0.11382559, 0.15314789, -0.036470848, -0.044826835, 0.028455702, -0.0035427034, -0.00041434218, -2.1412682e-05),
    11: (4.4252416, 0.029774264, -0.12896055, 0.11727498, -0.047066597, 0.002954864, 0.0038116928, -0.0013104277, 0.00028701374, -5.0810402e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0912, None),  # 1
    (2.0719, 0.7066, 1.54488),
    (-2.7692, 0.1152, None),
    (-3.9616, 0.2536, 1.63351),
    (55.4024, 0.4744, None),  # 5
    (-1.489, 0.65, 1.54488),
    (-0.881, 0.1321, None),
    (-3.1607, 0.55, 1.63351),
    (-35.0067, 0.4131, None),
    (-2.712, 0.3908, 1.54488),  # 10
    (6.4352, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.3012, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

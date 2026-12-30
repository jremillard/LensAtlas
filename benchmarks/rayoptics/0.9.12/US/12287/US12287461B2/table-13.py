"""Miniature camera lens, 7 elements, 6.48 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.19139

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7947, -0.00015161, -0.00061585, -0.00015863, 8.8794e-05, -3.3591e-05, 4.9239e-06, -1.6033e-07, -1.8115e-08, 1.1168e-09),
    2: (-84.4673, 0.017475, -0.017279, 0.0079789, -0.0025573, 0.00056738, -8.4759e-05, 8.122e-06, -4.4764e-07, 1.069e-08),
    4: (69.9784, 0.023689, -0.023792, 0.015462, -0.0059235, 0.001483, -0.00024426, 2.5304e-05, -1.4837e-06, 3.6896e-08),
    5: (2.9032, 0.016965, -0.022684, 0.017458, -0.0070904, 0.0018072, -0.0002872, 2.5923e-05, -1.0639e-06, 5.4111e-09),
    6: (-12.1274, 0.0078426, -0.013181, 0.0049265, -0.00040455, -0.00011551, 1.6328e-05, 5.9248e-06, -1.6888e-06, 1.1895e-07),
    7: (52.5975, -0.0099631, -0.018572, 0.018549, -0.0079599, 0.0017309, -0.00012876, -1.9618e-05, 4.4139e-06, -2.3881e-07),
    8: (3.7906, 0.015302, -0.029199, 0.02663, -0.012512, 0.003174, -0.0004159, 2.209e-05, 0.0, 0.0),
    9: (99.0, 0.0014361, -0.0058461, 0.0022874, -0.0011244, 0.00044934, -8.6325e-05, 6.0743e-06, 0.0, 0.0),
    10: (-3.5544, -0.029541, 0.018515, -0.005485, -0.00044521, 0.0010929, -0.00033067, 3.0944e-05, 0.0, 0.0),
    11: (0.1515, -0.059656, 0.024651, -0.0099853, 0.0022315, -0.00049295, 0.00025592, -7.7221e-05, 0.0, 0.0),
    12: (98.8992, -0.022453, -0.00029472, -0.0020391, 0.00064186, -0.00022165, 2.6048e-05, 0.0, 0.0, 0.0),
    13: (99.0, -0.025448, 0.0055703, -0.0051797, 0.0033985, -0.001845, 0.00062842, -0.0001168, 9.5625e-06, 0.0),
    14: (44.7848, -0.081121, 0.024368, -0.009097, 0.0044609, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    15: (-28.0879, -0.037866, 0.0057661, -0.0003534, -0.00024754, 7.2978e-05, -8.7912e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.378, 1.1247, 1.55),  # 1
    (8.66, 0.4869, None),
    (0.0, -0.1673, None),
    (-230.0, 0.45, 1.67),
    (9.8129, 0.2168, None),  # 5
    (3.8224, 0.7528, 1.55),
    (17.6102, 0.025, None),
    (6.0405, 0.8348, 1.55),
    (300.0, 0.025, None),
    (2.8621, 0.38, 1.67),  # 10
    (1.8622, 1.029, None),
    (28.4123, 0.6682, 1.67),
    (-18.975, 0.5558, None),
    (-13.9821, 0.75, 1.55),
    (4.6356, 0.1346, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5237, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=23.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

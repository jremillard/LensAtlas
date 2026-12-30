"""Camera lens, 6 elements, 11.6 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 5.20179

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.5674, -6.2307e-05, -6.7634e-05, -2.5029e-05, 1.3043e-05, -2.8434e-06, 3.5904e-07, -2.6728e-08, 1.075e-09, -1.7743e-11),
    3: (-7.6925, 0.0033416, -0.0009481, 0.00027714, -5.926e-05, 8.8179e-06, -8.8378e-07, 5.6958e-08, -2.1441e-09, 3.6171e-11),
    4: (-6.6335, -0.00966, -0.0024058, 0.00097829, -0.0001667, 4.1416e-07, 6.4351e-06, -1.3772e-06, 1.2889e-07, -4.7476e-09),
    5: (-3.4148, -0.0051549, -0.0032009, 0.0012965, -0.00027891, 4.7457e-05, -8.0342e-06, 1.0487e-06, -6.6185e-08, 9.6822e-10),
    6: (41.722, 0.013243, -0.0093703, 0.0046375, -0.0019817, 0.0007063, -0.00018216, 2.9243e-05, -2.547e-06, 9.1366e-08),
    7: (25.456, 0.0015418, -0.006473, 0.0027654, -0.00027124, -0.00015077, 5.4028e-05, -7.2609e-06, 4.3145e-07, -8.7244e-09),
    8: (-29.082, -0.018229, 0.013552, -0.0071267, 0.0034905, -0.001211, 0.00026363, -3.4034e-05, 2.3788e-06, -6.9562e-08),
    9: (-5.6939, -0.026903, 0.018261, -0.0087828, 0.0033605, -0.00088064, 0.00014363, -1.286e-05, 4.6172e-07, 1.6439e-09),
    11: (1.0795, -0.018362, 0.007156, -0.0038291, 0.0017977, -0.00058789, 0.00012899, -1.7739e-05, 1.3835e-06, -4.7078e-08),
    12: (8.2539, -0.0022777, 0.0010291, -0.0008579, 0.00054347, -0.00020913, 5.2841e-05, -8.2877e-06, 7.4121e-07, -2.8727e-08),
    13: (-8.1323, -0.0077315, 0.00018829, 1.4112e-05, -4.1405e-06, 4.8037e-07, -2.0736e-08, 2.8488e-10, 0.0, 0.0),
    14: (2.3764, -0.0043433, 0.00018399, -8.1697e-06, 2.4346e-07, -3.9072e-09, 2.9494e-11, -9.4742e-14, 7.1991e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.91, None),  # 1
    (9.307, 0.89, 1.5444),
    (-17.651, 0.483, None),
    (4.784, 0.488, 1.64),
    (2.889, 0.811, None),  # 5
    (-16.796, 0.536, 1.5444),
    (-13.886, 0.03, None),
    (15.079, 0.432, 1.64),
    (12.828, 0.24, None),
    (0.0, 0.18, None),  # 10: stop
    (8.898, 0.95, 1.5444),
    (-9.61, 3.739, None),
    (-8.561, 2.835, 1.5444),
    (12.229, 1.995, None),  # 14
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
lens = build(ROWS, angle=32.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Miniature camera lens, 6 elements, 6.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.47375

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2201, 0.006439, 0.0013886, -0.00019669, 1.0883e-05, -3.0157e-07, 4.0953e-09, -2.1596e-11),
    2: (-120.0, 0.065711, -0.099549, 0.16761, -0.16695, 0.095902, -0.029503, 0.0037718),
    3: (46.1744, -0.039953, 0.085056, -0.057295, 0.10096, -0.1538, 0.10455, -0.026584),
    4: (1.973, -0.11482, 0.2669, -0.20747, 0.098116, 0.39007, -0.73055, 0.40972),
    6: (33.1323, -0.10205, 0.36117, -0.38916, 0.44257, -0.46428, 0.25275, -0.049087),
    7: (-9.86, -0.14048, 0.39116, -0.20966, -0.4772, 1.2951, -1.4656, 0.61785),
    8: (3.0764, -0.13702, 0.21885, -0.19526, 0.39996, -0.60772, 0.50193, -0.17769),
    9: (99.0, -0.11827, 0.12513, -0.074847, 0.16576, -0.25847, 0.24848, -0.09008),
    10: (99.0, -0.3316, 0.07304, 0.061179, -0.24415, 0.32351, -0.25477, 0.076085),
    11: (-109.1045, -0.20795, 0.091843, 0.010777, -0.042071, 0.025504, -0.0065558, 0.00061494),
    12: (-0.6709, -0.046246, 0.011017, -0.00056883, 0.00095213, -0.00037553, 5.3741e-05, -2.7869e-06),
    13: (4.1528, -0.072364, 0.016992, -0.0026153, 0.00021871, -9.4942e-06, 2.03e-07, -1.6918e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.678, 0.8995, 1.55),  # 1
    (-10.681, 0.03, None),
    (8.387, 0.21, 1.67),
    (1.9872, 0.3089, None),
    (0.0, 0.03, None),  # 5
    (5.9187, 0.21, 1.55),
    (3.889, 0.3048, None),
    (5.1204, 0.3158, 1.65),
    (754.6976, 0.6296, None),
    (-21.9559, 0.21, 1.55),  # 10
    (7.1971, 1.3541, None),
    (-2.1774, 0.2933, 1.55),
    (-4.7195, 0.4025, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.0914, None),  # 15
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
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

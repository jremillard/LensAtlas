"""Miniature camera lens, 6 elements, 4.093 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.0465

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.41718, -0.019338859, 0.003481939, -0.012959576, 0.014393577, -0.010109806, 0.002822803, -0.000833),
    3: (-0.19404, -0.042018536, -0.002179058, 0.003952064, -0.004651771, -0.01282626, 0.007734172, -0.00287329),
    4: (-5.5942, 0.003875733, -0.042893134, 0.000551115, 0.035771718, -0.071680902, 0.028710898, -0.002624364),
    5: (12.046, -0.047185841, -0.031883507, -0.040500477, 0.056164394, -0.067739738, 0.027830816, -0.000907607),
    6: (-34861000000.0, -0.094159735, -0.049475656, -0.064876716, -0.010610422, 0.029118377, 0.004606847, -0.00175886),
    7: (-101630000.0, -0.065225466, 0.034614391, -0.14101621, 0.15341279, -0.085518891, 0.020630917, -0.000505645),
    8: (3.0057, -0.051732352, 0.040499073, 0.080988614, -0.053764408, -0.011917456, 0.0197, -0.00434),
    9: (-0.33539, 0.010225405, -0.033499107, 0.060426296, -0.037937689, 0.017564942, -0.00276, 3.47e-05),
    10: (-6.0771, 0.038928189, -0.19723224, 0.35719277, -0.43050731, 0.303, -0.111, 0.0163),
    11: (2.2815, -0.15542846, 0.23751449, -0.25542128, 0.171, -0.0639, 0.0124, -0.000978),
    12: (-9.4071, -0.15542846, 0.029633654, -0.002006543, -0.00026235, 1.30715e-05, 7.28e-06, -6.94e-07),
    13: (-5.6881, -0.10860102, 0.016899136, -0.00302066, 0.000326, -1.8e-05, 3.67e-07, -2.27e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.796, 0.281, 1.535),  # 1
    (0.0, 0.121, 1.535),  # 2: stop
    (2.108, 0.148, None),
    (2.363, 0.486, 1.514),
    (6.512, 0.345, None),  # 5
    (-264.306, 0.217, 1.621877),
    (-98.641, 0.261, None),
    (-2.795, 0.503, 1.742077),
    (-1.505, 0.036, None),
    (-1.612, 0.256, 1.614),  # 10
    (-6.218, 0.281, None),
    (1.755, 0.871, 1.707661),
    (1.725, 0.749, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.726, None),  # 15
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
lens = build(ROWS, angle=40.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

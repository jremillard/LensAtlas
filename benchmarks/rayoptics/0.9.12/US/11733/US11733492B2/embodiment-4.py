"""Wide-angle lens, 7 elements, 4.383 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.40824

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.67954, 0.036307, -0.011462, 0.0095262, -0.006256, 0.0029411, -0.00090514, 0.00017274, -1.8593e-05, 8.6096e-07),
    3: (0.549, 0.080385, -0.080271, 0.10738, -0.09869, 0.061158, -0.02488, 0.0063932, -0.00094187, 6.0633e-05),
    4: (0.49046, 0.030803, -0.13338, 0.25838, -0.29558, 0.19219, -0.059207, -0.00044725, 0.0049265, -0.00086759),
    5: (0.49228, -0.064005, 0.12141, -0.36511, 0.76927, -1.0771, 0.98338, -0.56247, 0.18278, -0.025683),
    7: (-110.12, -0.015042, -0.12487, 0.57044, -1.6544, 2.9178, -3.1947, 2.1143, -0.77552, 0.12102),
    8: (0.8092, -0.044279, -0.12031, 0.40385, -0.86272, 1.1593, -0.9742, 0.4942, -0.13852, 0.016478),
    9: (1.2534, -0.12552, 0.13645, -0.47399, 0.91129, -1.0154, 0.71364, -0.31847, 0.083118, -0.0096247),
    10: (-1.6017, -0.028453, 0.022964, -0.081178, 0.10232, -0.066398, 0.025136, -0.005806, 0.00080732, -5.3965e-05),
    11: (-0.30176, 0.0622, 0.033285, -0.084552, 0.060488, -0.021838, 0.0038771, -0.00017252, -3.8753e-05, 4.0886e-06),
    12: (24.102, -0.18506, 0.16184, -0.097912, 0.03929, -0.010165, 0.0017323, -0.00019288, 1.2846e-05, -3.8651e-07),
    13: (-12.962, 0.042045, -0.015935, -0.0056736, 0.0043465, -0.0012448, 0.00019935, -1.8334e-05, 9.0046e-07, -1.83e-08),
    14: (0.34829, 0.21564, -0.12395, 0.040492, -0.0089274, 0.0013275, -0.00012821, 7.6102e-06, -2.504e-07, 3.4779e-09),
    15: (-2.1695, -0.10271, 0.022147, -0.0035976, 0.00060203, -7.9771e-05, 6.782e-06, -3.4283e-07, 9.4254e-09, -1.0893e-10),
    16: (-3.8165, -0.063857, 0.02094, -0.0053703, 0.00096887, -0.00011409, 8.4728e-06, -3.8168e-07, 9.5201e-09, -1.0085e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.084, None),  # 1
    (-5.046, 0.357, 1.5444),
    (-4.092, 0.03, None),
    (2.381, 0.553, 1.5444),
    (3.551, 0.144, None),  # 5
    (0.0, 0.292, None),  # 6: stop
    (24.488, 0.699, 1.5444),
    (-4.358, 0.306, None),
    (-3.571, 0.436, 1.67),
    (-8.562, 0.314, None),  # 10
    (-3.337, 0.61, 1.5661),
    (-13.564, 0.034, None),
    (2.115, 0.733, 1.5346),
    (-5.409, 0.446, None),
    (3.447, 0.554, 1.5346),  # 15
    (1.207, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.473, None),  # 18
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=50.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 6 elements, 2.169 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.985909

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-12.614, 0.065366, -0.026382, 0.009029, -0.0022598, 0.00040003, -4.8522e-05, 3.8394e-06, -1.7892e-07, 3.7398e-09),
    3: (-30.0, 0.16228, -0.093561, 0.047435, -0.016296, 0.0029192, -0.00012412, -4.2341e-05, 6.9901e-06, -3.3336e-07),
    4: (-1.9702, 0.02532, -0.12249, 0.057292, 0.27604, -1.1859, 1.9301, -1.6021, 0.68788, -0.12196),
    5: (-0.68996, 0.051863, -0.6496, 4.83, -23.201, 69.799, -133.65, 159.1, -107.46, 31.564),
    7: (0.0, -0.014939, 0.22085, -1.82, -1.3833, 94.017, -612.56, 1870.8, -2850.7, 1738.1),
    8: (-0.067544, -0.47911, 1.7095, -5.7647, 14.162, -28.507, 47.668, -63.867, 55.595, -22.361),
    9: (-30.0, -0.58134, 1.4666, -3.124, 0.91669, 15.277, -47.432, 68.745, -51.596, 16.124),
    10: (0.0, -0.1835, 0.16883, 0.13934, -0.97914, 1.8045, -1.7985, 1.0455, -0.3387, 0.048478),
    11: (0.0, 0.046238, -0.1615, 0.27897, 0.21897, -1.2292, 1.6729, -1.123, 0.33809, -0.052043),
    12: (-2.3152, -0.15763, 0.51397, -1.2871, 1.9293, -1.7372, 0.97657, -0.33575, 0.064375, -0.0052609),
    13: (-14.044, -0.094774, -0.050916, 0.075931, -0.0344, 0.0047364, 0.0013567, -0.00059967, 8.3226e-05, -4.1329e-06),
    14: (-3.6367, -0.14489, 0.091254, -0.046795, 0.017838, -0.0048238, 0.00087369, -9.9572e-05, 6.4025e-06, -1.7548e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.064, None),  # 1
    (-2.375, 0.643, 1.5444),
    (-6.118, 0.72, None),
    (2.179, 0.353, 1.67),
    (3.056, 0.348, None),  # 5
    (0.0, -0.001, None),  # 6: stop
    (5.317, 0.622, 1.5444),
    (-2.054, 0.06, None),
    (1750.0, 0.35, 1.67),
    (5.671, 0.248, None),  # 10
    (-3.071, 0.929, 1.5444),
    (-0.959, 0.06, None),
    (1.378, 0.407, 1.5661),
    (0.686, 0.744, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.4, None),  # 16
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
lens = build(ROWS, angle=57.605)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

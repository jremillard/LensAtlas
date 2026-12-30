"""Wide-angle lens, 5 elements, 2.75 mm, f/2. RayOptics 0.9.12.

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
EPD = 1.36854

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-14.8019, 0.056867, -0.048725, 0.037887, -0.040206, 0.024493, -0.0093663, 0.0016532, 0.0, 0.0),
    2: (-5.9983, 0.090894, -0.075991, 0.047203, -0.077765, 0.011157, 0.025709, -0.0084275, 0.0, 0.0),
    4: (0.0, -0.058643, -0.5387, 5.041, -31.791, 120.69, -281.84, 394.14, -303.19, 98.841),
    5: (0.8622, 0.086286, -0.31475, 0.89024, -1.753, 2.176, -1.7859, 0.97462, -0.32762, 0.053654),
    6: (-38.6078, -0.048985, -0.10092, 0.54438, -0.91463, 0.70408, -0.23933, 0.0091612, 0.015037, -0.0028898),
    7: (7.368, 0.011404, -0.13815, 0.21101, -0.032173, -0.28202, 0.34896, -0.19033, 0.051722, -0.0057002),
    8: (0.2978, 0.13997, 0.033553, -0.57677, 1.0831, -0.90663, 0.37595, -0.06463, -0.0012813, 0.001193),
    9: (-3.9516, -0.05567, 0.14506, -0.40305, 0.41008, -0.044737, -0.19, 0.13868, -0.039282, 0.0040848),
    10: (-1.6748, 0.19505, -0.37692, 0.35142, -0.20328, 0.074347, -0.016522, 0.0019398, -6.472e-05, -4.86e-06),
    11: (-0.5875, -0.0091598, -0.1679, 0.18161, -0.11083, 0.042621, -0.010505, 0.0016011, -0.00013664, 4.9601e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1836, 0.3363, 1.64),  # 1
    (2.0324, 0.735, None),
    (0.0, 0.1944, None),
    (-18.8553, 0.8057, 1.76),
    (-1.9106, 0.132, None),  # 5
    (-2.8769, 0.3893, 1.64),
    (-4.7977, 0.7381, None),
    (-1.7902, 0.3487, 1.64),
    (-1.0639, 0.4668, None),
    (3.6914, 0.663, 1.64),  # 10
    (1.5788, 0.7757, None),
    (0.0, 0.21, 1.51),
    (0.0, 0.462423, None),  # 13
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
lens = build(ROWS, angle=53.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

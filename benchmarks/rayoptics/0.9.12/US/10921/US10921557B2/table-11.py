"""Telephoto lens, 4 elements, 4.232 mm, f/2.19. RayOptics 0.9.12.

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
EPD = 1.93148

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0576, -0.012762, -0.021151, 0.016782, -0.024137, 0.0071846, -0.0015325, 0.0),
    2: (-28.3241, 0.031977, -0.057865, 0.083184, -0.10469, 0.073509, -0.019755, 0.0),
    4: (0.328, -0.067136, -0.34551, 2.1253, -6.2494, 9.771, -6.2966, 0.0),
    5: (0.3446, -0.14229, -0.28744, 1.2418, -4.0581, 6.8061, -5.3201, 0.0),
    6: (1.0, -0.31293, -0.79039, 2.0954, -7.3127, 11.542, -9.3772, 0.0),
    7: (-46.8962, -0.12963, -0.23996, 0.4894, -0.62835, 0.67012, -0.26628, 0.0),
    8: (-3.0032, -0.087783, 0.10282, -0.039235, 0.0078333, -0.00084456, 4.5935e-05, -9.86e-07),
    9: (-30.9666, -0.12169, 0.062009, -0.023881, 0.0042808, -0.00039067, 1.822e-05, -3.5013e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3317, 0.6214, 1.537),  # 1
    (4.3172, 0.3788, None),
    (0.0, 0.2622, None),
    (2.3086, 0.23, 1.537),
    (2.2785, 0.4669, None),  # 5
    (-4.2961, 0.23, 1.622),
    (-9.2442, 0.7684, None),
    (-2.0717, 0.3222, 1.537),
    (-10.6683, 0.1052, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 0.3848, None),  # 11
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
lens = build(ROWS, angle=24.022)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

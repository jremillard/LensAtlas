"""Camera lens, 7 elements, 8.758 mm, f/1.43. RayOptics 0.9.12.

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
EPD = 6.12516

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00041819422, -7.5283287e-06, -9.1982304e-09, -1.9021301e-08, 8.2965064e-10, -2.3464025e-11, 0.0),
    4: (0.0, -0.00032861488, -5.2631022e-06, -3.9046962e-08, -7.7596891e-10, -5.4353054e-11, -1.0459621e-13, 0.0),
    12: (0.0, -0.0033564302, -1.9532312e-05, 5.6389325e-06, -1.8127486e-07, -1.1239438e-08, 1.0814989e-09, -2.4777305e-11),
    13: (0.0, -0.0047077616, -2.8475151e-05, -1.1213061e-06, 1.4458535e-06, -2.4194129e-07, 1.5389787e-08, -3.8569471e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-18.4652, 0.998, 1.5481),  # 1
    (8.59874, 2.964, None),
    (42.98107, 3.5, 1.8062),
    (-15.60883, 3.407, None),
    (0.0, 2.771, None),  # 5
    (9.8945, 3.654, 1.497),
    (-11.12066, 0.5, 1.7888),
    (-22.21528, 0.1, None),
    (25.80698, 0.5, 1.7888),
    (6.98348, 3.753, 1.816),  # 10
    (-20.69446, 0.1, None),
    (9.24551, 1.292, 1.693),
    (4.29146, 2.194, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.96, None),  # 15
    (0.0, 0.5, 1.5168),
    (0.0, 0.55, None),  # 17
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
lens = build(ROWS, angle=30.55)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

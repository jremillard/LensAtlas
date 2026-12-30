"""Wide-angle lens, 4 elements, 2.11 mm. RayOptics 0.9.12.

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
EPD = 0.522482

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-6.8651, 0.05364, -0.024023, 0.007056, -0.0011209, 7.1056e-05, 0.0, 0.0),
    2: (-35.6501, 0.02792, -0.022006, 0.011429, -0.0032859, 0.00046181, -2.4094e-05, 0.0),
    4: (18.9364, -0.122, 0.33876, -2.0485, 4.3005, -5.7356, 5.146, 0.0),
    5: (0.0, 0.022352, -0.50852, 3.2277, -10.985, 20.356, -20.225, 8.16),
    6: (0.0, 0.23449, -0.27867, 0.29778, 0.22, -0.47241, 0.28089, -0.060781),
    7: (-1.8616, 0.11179, -0.69193, 1.1772, -1.2014, 0.70601, -0.16416, 0.0),
    8: (-1.2418, -0.24249, 0.069167, 0.0096543, -0.024487, 0.0098264, -0.0012282, 0.0),
    9: (-4.5296, -0.098944, 0.034574, -0.010581, 0.0015575, -9.1089e-05, 1.7772e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.2332, 0.5355, 1.65),  # 1
    (-3.7103, 0.6298, None),
    (0.0, 0.1068, None),
    (-6.3529, 0.6046, 1.55),
    (-1.6261, 0.4843, None),  # 5
    (-1.1909, 0.6905, 1.55),
    (-0.6731, 0.05, None),
    (1.5238, 0.4702, 1.67),
    (0.6943, 0.4267, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.5916, None),  # 11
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
lens = build(ROWS, angle=49.11)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

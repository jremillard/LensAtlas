"""Camera lens, 7 elements, 8.469 mm, f/1.43. RayOptics 0.9.12.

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
EPD = 5.92234

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00025214326, -4.5973696e-07, -4.0995636e-07, 1.5382467e-08, -3.6913561e-10, 0.0, 0.0),
    4: (0.0, -0.00022037489, -3.3178477e-06, -3.6883093e-08, -2.7560032e-09, -2.5144417e-11, 3.1084308e-12, -1.1517492e-13),
    12: (0.0, -0.00017434616, -3.4264171e-05, 1.1123196e-05, -2.3077836e-06, 2.375123e-07, -1.2310838e-08, 2.5431801e-10),
    13: (0.0, 0.0002501701, 6.8482079e-05, -3.0647236e-05, 5.7059095e-06, -6.0091107e-07, 3.2022198e-08, -6.6527674e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-46.41, 0.85, 1.571),  # 1
    (6.55795, 5.638, None),
    (22.51701, 2.402, 1.8062),
    (-16.28053, 0.79, None),
    (0.0, 3.41, None),  # 5
    (18.6779, 3.258, 1.497),
    (-8.16992, 0.75, 1.7888),
    (-9.4806, 0.29, None),
    (-9.61268, 0.75, 1.7888),
    (10.02255, 4.005, 1.816),  # 10
    (-12.44593, 0.1, None),
    (9.32415, 2.652, 1.693),
    (7.18184, 2.707, None),
    (0.0, 0.4, 1.5168),
    (0.0, 3.225, None),  # 15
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
lens = build(ROWS, angle=30.05)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

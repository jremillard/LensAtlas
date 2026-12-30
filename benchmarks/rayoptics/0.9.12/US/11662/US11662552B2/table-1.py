"""Telephoto lens, 7 elements, 15.5 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.23501

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.761, 0.000662, 8.6e-05, -3e-06, 1e-06, -1.14e-07),
    5: (0.0, 0.00455, -0.00015, -1.6e-05, 3e-06, -1.36e-07),
    6: (0.0, -0.00246, 0.000441, -4.7e-05, 6e-06, -2.89e-07),
    7: (0.0, -0.0145, 0.00179, -0.0005, 8.6e-05, -1.3e-05),
    8: (0.0, -0.00832, 0.00258, -0.000744, 0.000102, -1.4e-05),
    9: (0.0, -0.00868, 0.00334, -0.00125, 0.000159, -7e-06),
    10: (0.0, 0.0155, -0.00386, -0.00173, 0.000392, -1.7e-05),
    11: (0.0, 0.0212, -0.004, 0.000144, 0.000332, -0.000113),
    12: (0.0, -0.0245, 0.00335, 0.0022, -0.000485, -3.9e-05),
    13: (0.0, -0.0248, 0.00547, -0.000646, -2e-05, 1.1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.25, 1.723),  # 1
    (0.0, 2.25, 1.723),
    (0.0, 1.32, None),
    (4.172, 2.262939, 1.537),
    (-5.486, 0.03, None),  # 5
    (-7.809, 1.023728, 1.621),
    (3.32, 0.311996, None),
    (5.461, 1.860203, 1.679),
    (-62.307, 0.999982, None),
    (-7.5, 0.652353, 1.621),  # 10
    (-20.523, 0.036444, None),
    (13.646, 0.943852, 1.547),
    (6.769, 1.0, None),
    (0.0, 0.7, 1.723),
    (0.0, 0.7, 1.723),  # 15
    (0.0, 1.0, None),
    (0.0, 0.11, None),
    (0.0, 3.384, None),  # 18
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
lens = build(ROWS, angle=8.93)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

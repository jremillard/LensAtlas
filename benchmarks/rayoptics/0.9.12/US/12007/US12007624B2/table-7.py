"""Camera lens, 6 elements, 16.31 mm. RayOptics 0.9.12.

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
EPD = 4.0525

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.9421, -2.7746e-05, -9.5168e-07, -6.1404e-09, -8.5528e-11, 6.4854e-13),
    2: (-3.3719, -2.4279e-05, -1.4894e-06, -1.8092e-08, -8.8118e-11, 3.62e-12),
    7: (-0.417, -8.6229e-05, -8.9364e-08, 1.6333e-09, -1.6762e-11, 4.3791e-14),
    8: (0.0049, 8.5305e-05, 1.4644e-08, 1.9477e-09, -1.2161e-11, 5.134e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.5436, 3.7869, 1.81),  # 1
    (9.93, 3.4294, None),
    (0.0, 1.7586, None),
    (-39.7055, 0.95, 1.85),
    (24.476, 5.0672, 1.62),  # 5
    (-17.9424, 0.15, None),
    (25.3715, 5.4673, 1.59),
    (-15.5242, 0.15, None),
    (9.3452, 5.2608, 1.5),
    (55.3539, 0.95, 1.63),  # 10
    (6.0617, 3.5, None),
    (0.0, 0.95, 1.52),
    (0.0, 3.6102, None),  # 13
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
lens = build(ROWS, angle=15.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 15 elements, 14.2 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 4.89655

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.831168, -5.8768e-06, -2.09911e-09, -2.83619e-11, 1.58639e-14),
    29: (0.0, 2.12768e-05, -1.43503e-08, 4.82905e-10, -5.43468e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (50.3471, 3.5, 1.80518),  # 1
    (29.3671, 8.54, None),
    (51.3387, 3.5, 1.58312),
    (16.0862, 9.14, None),
    (60.7996, 6.27, 1.65411),  # 5
    (-157.9678, 1.24, None),
    (-111.3574, 2.0, 1.60311),
    (17.1852, 6.91, None),
    (-80.2956, 2.0, 1.60311),
    (17.4553, 7.2, 1.65411),  # 10
    (-130.8727, 0.15, None),
    (41.4919, 3.51, 1.69894),
    (-427.9398, 6.44, None),
    (26.4145, 2.46, 1.58267),
    (9153.9089, 3.18, None),  # 15
    (0.0, 1.34, None),
    (-72.7688, 1.0, 1.8348),
    (32.6144, 0.15, None),
    (16.2812, 3.39, 1.5927),
    (-47.1917, 0.15, None),  # 20
    (338.4792, 1.0, 1.834),
    (10.4916, 5.16, 1.497),
    (-15.6629, 1.61, None),
    (-10.489, 1.2, 1.834),
    (-88.1324, 0.15, None),  # 25
    (78.3131, 7.18, 1.497),
    (-13.9705, 0.15, None),
    (-69.8214, 4.5, 1.58312),
    (-23.1579, 40.387038, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
out["bf"] = focus(lens)
lens = build(ROWS, angle=57.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

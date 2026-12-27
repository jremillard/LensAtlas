"""US10185131B2/example-11: zoom lens, 9 elements, 12 to 45.6 mm, f/3.63 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (12.0, 3.63, 47.51, 23.62, 10.37, 1.37),
    2: (23.34, 5.0, None, 8.88, 10.64, 8.17),
    3: (45.6, 6.5, None, 2.0, 9.81, 23.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.08236e-06, 2.03954e-07, -1.46805e-10, 0.0),
    4: (0.0, 5.21886e-06, 2.45894e-07, 0.0, 0.0),
    7: (0.0, -3.82772e-05, 1.95822e-08, 0.0, 0.0),
    8: (0.0, 1.05719e-04, 1.08481e-06, 0.0, 0.0),
    13: (0.0, 5.43769e-06, 4.60911e-06, -2.76062e-07, 1.31726e-08),
    17: (0.0, 5.8255e-06, 2.39336e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.8, 0.5, (1.94595, 17.98)),  # 1
        (15.484, 6.59, None),
        (-70.372, 0.5, (1.8061, 40.92)),
        (21.155, 0.67, None),
        (19.609, 4.41, (1.94595, 17.98)),  # 5
        (421.341, d6, None),
        (8.308, 4.0, (1.497, 81.61)),
        (35.848, 0.5, None),
        (25.929, 2.12, (1.497, 81.61)),
        (-33.929, 0.5, (2.00069, 25.46)),  # 10
        (-83.621, 1.0, None),
        (0.0, 1.32, None),  # 12: stop
        (258.544, 3.92, (1.58313, 59.38)),
        (-5.22, 0.5, (1.8061, 40.92)),
        (-23.925, d15, None),  # 15
        (-8.2, 0.5, (1.497, 81.61)),
        (-24.601, d17, None),
        (0.0, 2.6, (1.51633, 64.14)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

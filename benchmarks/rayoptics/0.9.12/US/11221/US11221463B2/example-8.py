"""US11221463B2/example-8: zoom lens, 14 elements, 8.15 to 24.57 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d11, d21
    1: (8.15, 4.08, 57.725, 24.47, 23.01, 1.0),
    2: (14.15, 4.08, None, 8.6, 10.12, 14.51),
    3: (24.57, 4.08, None, 1.0, 3.12, 36.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.15842e-05, -6.0187e-09, 2.26869e-15),
    4: (-0.82, -2.95216e-05, -6.2316e-08, -1.51016e-13),
    13: (0.0, -8.67423e-06, 3.68045e-08, -1.97992e-10),
    14: (0.0, 3.9311e-05, 3.52998e-08, -3.5165e-12),
    22: (0.0, -2.5e-05, -1.33516e-08, 0.0),
    23: (0.0, 2.12952e-05, -2.60853e-08, 0.0),
}  # fmt: skip


def rows(d7, d11, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (154.92, 2.4, (1.62041, 60.29)),  # 1
        (20.605, 5.0, None),
        (27.657, 2.5, (1.7432, 49.34)),
        (12.005, 11.13, None),
        (-31.084, 1.8, (1.437, 95.1)),  # 5
        (50.401, 2.93, (1.90043, 37.37)),
        (-171.106, d7, None),
        (32.943, 4.8, (1.51742, 52.43)),
        (-25.225, 0.79, (1.883, 40.76)),
        (-89.573, 3.3, (1.6727, 32.1)),  # 10
        (-72.117, d11, None),
        (0.0, 1.3, None),  # 12: stop
        (16.258, 6.27, (1.497, 81.54)),
        (-355.891, 2.21, None),
        (1406.028, 1.88, (1.43875, 94.66)),  # 15
        (-46.077, 2.74, None),
        (362.878, 0.9, (1.8061, 40.92)),
        (11.398, 3.09, (1.497, 81.61)),
        (44.995, 0.74, None),
        (335.744, 2.31, (1.54072, 47.23)),  # 20
        (-35.214, d21, None),
        (127.093, 4.8, (1.4971, 81.56)),
        (-21.252, 1.0, None),
        (-107.974, 1.5, (2.001, 29.13)),
        (203.62, 14.56, None),  # 25
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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

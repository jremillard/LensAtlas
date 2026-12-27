"""US9134517B2/example-3: zoom lens, 15 elements, 12.62 to 121.77 mm, f/4.01 to 6.36. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d23
    1: (12.62, 4.01, 45.69, 0.88, 25.48, 2.83, 6.09),
    2: (39.2, 5.27, None, 19.1, 10.68, 6.29, 19.19),
    3: (121.77, 6.36, None, 36.95, 0.3, 13.52, 22.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.74904e-05, -9.35426e-08, 1.48532e-10),
    9: (0.08, 5.18402e-07, -2.49219e-08, -9.25312e-10),
    15: (0.0, -1.60054e-05, -4.62673e-08, -5.5659e-10),
    16: (-1.035, 2.54138e-05, 1.62408e-07, 1.26002e-10),
    17: (0.0, 4.37606e-05, 0.0, 0.0),
    22: (0.0, -1.31531e-04, 0.0, 0.0),
    23: (0.0, -9.70573e-05, -6.06344e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d23):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.0, 1.2, (2.00069, 25.46)),  # 1
        (50.93, 3.15, (1.497, 81.61)),
        (78.946, 0.29, None),
        (61.534, 3.81, (1.72916, 54.68)),
        (383.781, 0.3, None),  # 5
        (45.278, 3.7, (1.6516, 58.55)),
        (143.253, d7, None),
        (588.995, 1.0, (1.88202, 37.22)),
        (10.902, 5.02, None),
        (-30.0, 1.0, (1.883, 40.76)),  # 10
        (-174.262, 0.3, None),
        (68.293, 2.86, (1.94595, 17.98)),
        (-33.4, 0.68, None),
        (-23.0, 1.0, (1.88202, 37.22)),
        (-63.425, d15, None),  # 15
        (12.933, 3.18, (1.58313, 59.38)),
        (-65.666, 1.0, None),
        (0.0, 2.0, None),  # 18: stop
        (19.661, 1.0, (1.90366, 31.32)),
        (8.278, 3.83, (1.48749, 70.23)),  # 20
        (-30.597, d21, None),
        (431.714, 1.0, (1.52542, 55.78)),
        (12.418, d23, None),
        (-56.046, 3.56, (1.497, 81.61)),
        (-19.695, 0.3, None),  # 25
        (-82.936, 1.0, (1.90366, 31.32)),
        (989.114, 3.04, (1.497, 81.61)),
        (-40.0, 12.34, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 30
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

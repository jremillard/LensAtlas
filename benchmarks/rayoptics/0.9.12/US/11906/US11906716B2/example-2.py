"""US11906716B2/example-2: zoom lens, 17 elements, 24.8 to 67.9 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d25, d27, d33
    1: (24.8, 2.92, 42.54, 2.0, 21.479, 9.801, 5.195, 2.295, 5.89, 11.75486),
    2: (50.0, 2.92, None, 18.194, 6.645, 4.462, 13.414, 3.824, 2.0, 26.070702),
    3: (67.9, 2.92, None, 30.046, 2.0, 1.5, 18.76, 2.737, 2.087, 29.332644),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.34838e-06, -2.30274e-09, 1.34342e-12, 2.08876e-15),
    15: (0.0, -4.08736e-06, 2.82731e-09, -1.71368e-11, 2.8158e-14),
    27: (0.0, 9.7733e-06, -1.31611e-08, 7.02329e-11, -1.28887e-13),
    30: (0.0, -3.68898e-06, -1.92901e-08, 3.36794e-11, -8.19805e-14),
}  # fmt: skip


def rows(d5, d13, d18, d21, d25, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (282.3733, 2.5, (1.84666, 23.8)),  # 1
        (123.2365, 5.647, (1.7725, 49.62)),
        (1180.1775, 0.2, None),
        (59.2907, 4.31, (1.816, 46.59)),
        (98.9987, d5, None),  # 5
        (205.3191, 2.0, (1.74389, 49.53)),
        (19.22, 9.185, None),
        (-74.7032, 1.3, (1.83481, 42.73)),
        (64.3697, 0.324, None),
        (41.9771, 5.683, (1.78472, 25.64)),  # 10
        (-72.0408, 4.071, None),
        (-26.6709, 1.3, (1.603, 65.44)),
        (-52.5345, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (84.6431, 3.039, (1.58913, 61.15)),  # 15
        (-4073.6051, 0.2, None),
        (42.414, 5.438, (1.59319, 67.9)),
        (-143.7473, d18, None),
        (74.9775, 1.3, (1.738, 32.33)),
        (20.986, 9.09, (1.49782, 82.57)),  # 20
        (-48.9247, d21, None),
        (-23.9603, 1.2, (1.738, 32.33)),
        (-52.8529, 0.955, None),
        (113.2572, 5.8, (1.59349, 66.99)),
        (-32.112, d25, None),  # 25
        (-120.6162, 3.5, (1.74389, 49.53)),
        (-50.8923, d27, None),
        (-61.4253, 3.215, (1.94595, 17.98)),
        (-34.3446, 0.2, None),
        (-69.3409, 1.5, (1.85108, 40.12)),  # 30
        (72.0715, 6.683, None),
        (-23.115, 1.4, (1.6968, 55.52)),
        (-36.7553, d33, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

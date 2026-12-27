"""US8711489B2/example-1-2: zoom lens, 10 elements, 12.243 to 48.956 mm, f/3.64 to 6.48. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d14, d18
    1: (12.243, 3.64, 44.855, 6.6446, 30.0675, 3.8142, 6.8162),
    2: (24.463, 5.21, None, 9.3245, 12.3503, 7.9355, 17.732),
    3: (48.956, 6.48, None, 5.9114, 1.5559, 19.7513, 20.1237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.2447, 2.0075e-05, -2.7611e-07, 2.4894e-10, 3.5331e-12, -9.3037e-15),
    4: (-1.0662, 2.1822e-05, -3.0982e-07, -1.7795e-09, 1.984e-11, -5.0306e-14),
    9: (0.0, -3.8287e-05, -4.3941e-08, 1.5034e-10, 1.3526e-11, 0.0),
    10: (0.0, 6.6094e-05, -2.9345e-08, -1.6201e-09, 3.6897e-11, 0.0),
    17: (-82.6051, 2.9743e-04, -7.3765e-06, 9.2595e-08, -8.7606e-10, 0.0),
    18: (-271.4873, 2.8604e-04, -6.8173e-06, 8.5146e-08, -7.3142e-10, 0.0),
}  # fmt: skip


def rows(d6, d8, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.2207, 2.14, (1.7725, 49.6)),  # 1
        (16.3269, 5.12, None),
        (41.8793, 1.5, (1.58313, 59.38)),
        (14.4691, 3.85, None),
        (23.9939, 3.8, (1.8081, 22.76)),  # 5
        (103.8698, d6, None),
        (-24.8418, 1.2, (1.741, 52.64)),
        (-100.0, d8, None),
        (14.0498, 4.3, (1.58313, 59.38)),
        (-31.7996, 1.3, None),  # 10
        (0.0, 1.9, None),  # 11: stop
        (179.0098, 1.0, (1.834, 37.16)),
        (10.8826, 5.0, (1.497, 81.54)),
        (-18.939, d14, None),
        (128.8505, 1.0, (1.83481, 42.71)),  # 15
        (15.2795, 1.58, None),
        (37.2148, 2.0, (1.53071, 55.69)),
        (57.5081, d18, None),
        (-75.0639, 2.48, (1.75211, 25.05)),
        (-23.7233, 11.1634, None),  # 20
        (0.0, 4.08, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

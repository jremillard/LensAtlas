"""US8526121B2/example-2: zoom lens, 14 elements, 3.35 to 38.2 mm, f/1.85 to 3.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d18, d24, d27
    1: (3.35, 1.85, 42.11, 0.5, 32.88, 10.19, 5.9, 3.52),
    2: (16.31, 3.07, 10.52, 23.04, 10.34, 2.28, 10.22, 7.1),
    3: (38.2, 3.5, 4.53, 31.08, 2.3, 2.17, 10.5, 6.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.14768, -7.21471e-05, 4.71537e-09, -2.68497e-09),
    20: (0.0, 4.26534e-05, 4.8745e-07, 0.0),
    23: (-0.25524, -5.41365e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d18, d24, d27):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-99.101, 1.35, (1.90721, 27.9)),  # 1
        (37.844, 1.82, None),
        (42.833, 3.36, (1.48749, 70.4)),
        (530.218, 0.18, None),
        (126.072, 0.55, (1.90942, 25.4)),  # 5
        (63.15, 4.15, (1.883, 40.8)),
        (-62.932, 0.18, None),
        (39.838, 3.57, (1.883, 40.8)),
        (343.83, d9, None),
        (68.427, 0.7, (1.91316, 23.6)),  # 10
        (7.135, 2.5, None),
        (-42.334, 0.6, (1.90253, 31.7)),
        (22.079, 1.77, None),
        (-12.259, 1.44, (1.88294, 40.8)),
        (-30.772, 0.1, None),  # 15
        (53.054, 2.28, (1.92286, 18.9)),
        (-16.86, d17, None),
        (0.0, d18, None),  # 18: stop
        (10.555, 3.12, (1.58313, 59.4)),
        (-64.128, 6.34, None),  # 20
        (59.706, 1.0, (1.79088, 23.2)),
        (7.065, 1.1, None),
        (8.61, 4.43, (1.58313, 59.4)),
        (-500.0, d24, None),
        (9.655, 3.31, (1.48749, 70.4)),  # 25
        (-14.871, 1.1, (1.92286, 18.9)),
        (-30.439, d27, None),
        (0.0, 0.5, (1.51633, 64.1)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl / 1.51633
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

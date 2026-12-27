"""US8537268B2/embodiment-7: zoom lens, 10 elements, 5.272 to 12.369 mm, f/2.07 to 2.84. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2717, 2.07088, 45.4638, 21.1433, 5.1978, 4.3071, 3.6857, 0.882937),
    2: (8.0449, 2.39329, None, 9.0882, 4.5253, 5.6179, 5.1275, 0.879159),
    3: (12.3686, 2.84225, None, 1.5, 3.0, 7.3043, 7.7238, 0.87183),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.26824, 5.43364e-04, -3.63781e-06, 3.76202e-08, -1.54277e-10, 0.0),
    5: (2.52789, -2.27749e-04, -7.29711e-06, 1.70633e-07, -8.51234e-09, 0.0),
    10: (-0.079835, -2.36469e-04, 8.10456e-06, -7.93887e-07, 2.43425e-08, 0.0),
    17: (0.0, 1.92768e-05, 1.34964e-05, -1.53164e-06, 7.61713e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (114.432, 2.3, (1.68966, 53)),  # 1
        (7.309, 4.127, None),
        (12.668, 2.2, (1.92286, 20.9)),
        (16.837, d4, None),
        (11.367, 2.119, (1.80359, 40.8)),  # 5
        (-22.154, 0.005, (1.56732, 42.8)),
        (-22.154, 0.5, (1.8061, 33.3)),
        (14.158, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (9.52, 2.65, (1.68863, 52.8)),  # 10
        (-90.068, 0.485, None),
        (11.276, 1.495, (1.83481, 42.7)),
        (-21.348, 0.005, (1.56732, 42.8)),
        (-21.348, 0.4, (1.72825, 28.3)),
        (5.843, d15, None),  # 15
        (12.759, 2.441, (1.60602, 57.4)),
        (281.13, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d19, None),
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

"""US8885265B2/embodiment-3: zoom lens, 6 elements, 5.2 to 19.387 mm, f/3.16 to 6.83. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2, 3.162, 37.3921, 11.4974, 3.6804, 3.1825, 0.428193),
    2: (10.0667, 4.50406, None, 4.6086, 9.0366, 2.3788, 0.423282),
    3: (19.3865, 6.82842, None, 0.5, 17.173, 2.8899, 0.45048),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, 8.48496e-05, -1.14574e-05, -1.84821e-06, 5.19667e-07, -6.35477e-08, 3.64172e-09, -7.48738e-11),
    4: (0.0, -3.21723e-04, -4.01299e-05, 2.07787e-06, -1.73797e-07, 6.49639e-09, 0.0, 0.0),
    9: (0.0, 1.0614e-04, 3.4661e-04, -4.41339e-04, 7.12444e-05, -6.0983e-06, 0.0, 0.0),
    10: (0.0, 6.7007e-03, 4.67279e-04, -2.98067e-04, 1.26587e-05, 0.0, 0.0, 0.0),
    11: (0.0, 6.71872e-06, -3.79147e-05, 8.40899e-06, -2.86815e-07, 2.78882e-09, 0.0, 0.0),
    12: (0.0, 4.44173e-04, -6.87996e-05, 7.72775e-06, -7.73645e-08, -3.45164e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2000.0, 0.3, (1.72916, 54.7)),  # 1
        (5.1521, 1.3422, None),
        (8.0445, 1.5038, (1.6069, 27)),
        (21.9664, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.9162, 2.3191, (1.883, 40.8)),
        (-6.9157, 0.5391, (1.78472, 25.7)),
        (6.1514, 0.3, None),
        (3.8224, 0.8, (1.5431, 56)),
        (3.9588, d10, None),  # 10
        (488.6311, 1.5755, (1.5431, 56)),
        (-10.5296, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d14, None),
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

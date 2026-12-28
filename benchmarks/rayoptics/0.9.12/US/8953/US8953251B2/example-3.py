"""US8953251B2/example-3: zoom lens, 13 elements, 5.17 to 57.82 mm, f/3.41 to 5.77. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (5.17, 3.41, 33.09, 0.44, 5.44, 16.2, 3.13, 7.53, 6.09),
    2: (13.78, 4.89, 15.7, 5.04, 4.72, 4.23, 15.1, 7.08, 6.53),
    3: (57.82, 5.77, 3.83, 17.84, 0.74, 1.85, 17.48, 10.43, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.00217063, -4.2755e-05, 7.68348e-06, -4.89239e-07, 1.51359e-08),
    17: (0.0662493, -2.27638e-04, 3.94832e-07, -1.54196e-07, -5.44903e-09),
    18: (0.0, -4.3892e-05, 4.64653e-06, -4.11975e-07, 0.0),
    21: (0.0, 2.41988e-04, 9.0858e-06, 7.24863e-08, 5.86327e-09),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.333, 0.88, (1.84666, 23.9)),  # 1
        (20.393, 4.38, (1.48749, 70.2)),
        (270.389, 0.06, None),
        (22.406, 2.63, (1.7725, 49.6)),
        (121.516, d5, None),  # 5
        (81.75, 0.88, (1.85135, 40.1)),
        (5.63, 3.5, None),
        (-14.052, 0.5, (1.883, 40.8)),
        (62.414, 0.19, None),
        (15.831, 1.88, (1.95906, 17.5)),  # 10
        (-85.235, d11, None),
        (-119.71, 0.5, (1.48749, 70.2)),
        (52.711, 0.63, None),
        (0.0, 7.75, (1.834, 37.2)),
        (0.0, d15, None),  # 15
        (0.0, 0.13, None),  # 16: stop
        (8.125, 2.38, (1.76802, 49.2)),
        (-339.468, 0.19, None),
        (10.87, 0.63, (1.90366, 31.3)),
        (6.175, 1.75, None),  # 20
        (603.604, 3.25, (1.58313, 59.4)),
        (-4.803, 0.5, (1.834, 37.2)),
        (-11.166, 0.75, None),
        (0.0, d24, None),
        (-29.905, 0.5, (1.883, 40.8)),  # 25
        (-226.086, d26, None),
        (13.651, 2.63, (1.48749, 70.2)),
        (-42.986, d28, None),
        (0.0, 0.38, (1.51633, 64.1)),
        (0.0, 1.63, None),  # 30
        (0.0, 0.63, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

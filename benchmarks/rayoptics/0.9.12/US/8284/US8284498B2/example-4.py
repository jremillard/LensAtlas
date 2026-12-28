"""US8284498B2/example-4: zoom lens, 12 elements, 4.53 to 44.31 mm, f/1.85 to 2.88. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23
    1: (4.53, 1.85, 37.49, 0.68, 21.09, 15.74, 5.91, 7.07),
    2: (21.95, 2.62, 8.99, 21.09, 5.35, 5.05, 5.51, 13.5),
    3: (44.31, 2.88, 4.48, 28.26, 2.7, 2.35, 3.6, 13.59),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.46246, 3.98811e-05, -2.10269e-09, 1.1402e-11),
    19: (-0.997784, -4.36903e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.796, 1.8, (1.84666, 23.9)),  # 1
        (32.207, 6.5, (1.60311, 60.6)),
        (889.522, 0.2, None),
        (32.514, 3.26, (1.6968, 55.5)),
        (89.238, d5, None),  # 5
        (70.612, 1.0, (1.883, 40.8)),
        (8.16, 3.96, None),
        (169.349, 0.85, (1.8061, 33.3)),
        (17.698, 2.08, None),
        (-27.858, 0.8, (1.804, 46.6)),  # 10
        (86.365, 0.09, None),
        (23.231, 2.33, (1.92286, 18.9)),
        (-66.34, d13, None),
        (0.0, d14, None),  # 14: stop
        (12.888, 2.94, (1.58313, 59.4)),  # 15
        (-151.329, 5.31, None),
        (1337.235, 0.8, (1.80518, 25.4)),
        (14.239, 0.19, None),
        (16.466, 2.44, (1.58313, 59.4)),
        (-30.911, d20, None),  # 20
        (22.924, 2.21, (1.6968, 55.5)),
        (-28.432, 0.8, (1.84666, 23.9)),
        (-115.18, d23, None),
        (0.0, 0.19, (1.544, 60)),
        (0.0, 0.26, (1.544, 60)),  # 25
        (0.0, 0.8, (1.514, 70)),
        (0.0, 0.19, (1.544, 60)),
        (0.0, 1.0, None),
        (0.0, 0.5, (1.49, 70)),
        (0.0, 1.0, None),  # 30
        (0.0, -0.01, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8284498B2/example-5: zoom lens, 12 elements, 3.97 to 38.9 mm, f/1.85 to 2.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d31
    1: (3.97, 1.85, 41.16, 0.68, 22.99, 15.41, 3.54, 6.77, 0.001424),
    2: (20.23, 2.62, 9.74, 19.89, 4.3, 6.0, 7.43, 11.79, -0.004962),
    3: (38.9, 2.88, 5.1, 26.64, 2.18, 2.24, 4.67, 13.66, 0.009525),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.104, 1.25699e-05, 4.59169e-08, 1.1402e-11),
    19: (-1.35359, -3.00917e-05, 3.13643e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.044, 1.8, (1.84666, 23.9)),  # 1
        (32.377, 7.98, (1.60311, 60.6)),
        (384.477, 0.2, None),
        (29.483, 3.37, (1.6968, 55.5)),
        (70.172, d5, None),  # 5
        (53.719, 1.0, (1.883, 40.8)),
        (8.281, 4.02, None),
        (65.026, 0.85, (1.8061, 33.3)),
        (14.683, 2.24, None),
        (-29.241, 0.8, (1.804, 46.6)),  # 10
        (58.25, 0.12, None),
        (21.358, 2.23, (1.92286, 18.9)),
        (-90.257, d13, None),
        (0.0, d14, None),  # 14: stop
        (12.709, 3.22, (1.58313, 59.4)),  # 15
        (-213.627, 4.58, None),
        (111.036, 0.8, (1.80518, 25.4)),
        (14.346, 0.44, None),
        (17.01, 2.46, (1.58313, 59.4)),
        (-30.355, d20, None),  # 20
        (21.876, 2.45, (1.6968, 55.5)),
        (-23.378, 0.8, (1.84666, 23.9)),
        (-187.189, d23, None),
        (0.0, 0.19, (1.544, 60)),
        (0.0, 0.26, (1.544, 60)),  # 25
        (0.0, 0.8, (1.514, 70)),
        (0.0, 0.19, (1.544, 60)),
        (0.0, 1.0, None),
        (0.0, 0.5, (1.49, 70)),
        (0.0, 1.0, None),  # 30
        (0.0, d31, None),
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

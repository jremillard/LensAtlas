"""US8878982B2/example-5: zoom lens, 16 elements, 3.59 to 36.05 mm, f/1.4 to 3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d27, d30, d32
    1: (3.59, 1.4, 35.4, 1.11, 10.0, 17.15, 6.76, 1.5, 3.99859),
    2: (14.03, 2.58, 9.15, 17.49, 4.58, 6.19, 2.88, 5.37, 4.007423),
    3: (36.05, 3.0, 3.57, 23.25, 2.5, 2.5, 3.34, 4.92, 4.000415),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -1.937e-04, 1.968e-07, -1.475e-08),
    24: (0.0, 8.161e-06, -2.229e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-445.578, 1.4, (2.00069, 25.5)),  # 1
        (45.403, 4.63, (1.6968, 55.5)),
        (-113.613, 0.15, None),
        (48.425, 2.47, (1.804, 46.6)),
        (183.964, 0.15, None),  # 5
        (28.615, 3.09, (1.804, 46.6)),
        (78.172, d7, None),
        (-299.776, 0.8, (1.883, 40.8)),
        (6.454, 1.93, None),
        (-40.545, 0.6, (1.83481, 42.7)),  # 10
        (30.252, 1.39, None),
        (-9.815, 0.6, (2.001, 29.1)),
        (-30.952, 0.16, None),
        (84.51, 2.0, (1.94595, 18)),
        (-15.051, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (32.773, 3.33, (1.58313, 59.4)),
        (-24.703, 0.15, None),
        (-182.27, 2.4, (1.48749, 70.2)),
        (-32.549, 0.3, None),  # 20
        (26.751, 0.8, (2.00069, 25.5)),
        (12.48, 2.54, None),
        (21.274, 5.2, (1.58313, 59.4)),
        (-12.75, 1.78, None),
        (32.027, 1.12, (1.92286, 18.9)),  # 25
        (109.308, 0.8, (1.91082, 35.3)),
        (11.929, d27, None),
        (11.11, 4.24, (1.59282, 68.6)),
        (-14.053, 0.8, (1.92286, 18.9)),
        (-33.885, d30, None),  # 30
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d32, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

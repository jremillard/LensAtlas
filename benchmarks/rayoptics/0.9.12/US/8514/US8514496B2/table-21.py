"""US8514496B2/table-21: zoom lens, 14 elements, 18.6 to 131.83 mm, f/3.6 to 5.81. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.35, 2.5, 19.392, 7.397, 36.820009),
    2: (70.08, 5.2, 11.16, 32.793, 6.64, 2.442, 60.703874),
    3: (131.83, 5.81, 6.01, 44.107, 1.946, 1.9, 69.641398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.278e-05, -8.984e-08, 2.257e-10, -1.012e-13),
    26: (0.0, 5.045e-05, 1.998e-07, 5.18e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (139.583, 1.8, (1.84666, 23.8)),  # 1
        (61.443, 7.709, (1.5168, 64.2)),
        (-439.811, 0.15, None),
        (50.391, 5.008, (1.7725, 49.6)),
        (149.603, d5, None),  # 5
        (5919.346, 0.2, (1.52972, 42.7)),
        (187.094, 1.25, (1.83481, 42.7)),
        (12.54, 5.27, None),
        (-39.288, 1.22, (1.83481, 42.7)),
        (49.013, 0.5, None),  # 10
        (29.258, 3.68, (1.84666, 23.8)),
        (-29.258, 0.685, None),
        (-19.62, 1.25, (1.7725, 49.6)),
        (-111.613, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (57.787, 2.282, (1.48749, 70.4)),
        (-57.787, 0.5, None),
        (22.604, 3.437, (1.48749, 70.4)),
        (-186.802, 0.657, None),
        (-40.215, 1.3, (1.70154, 41.2)),  # 20
        (267.58, d21, None),
        (20.484, 5.317, (1.497, 81.6)),
        (-43.744, 1.916, None),
        (-168.751, 1.5, (1.8044, 39.6)),
        (14.905, 4.514, (1.58913, 61.2)),  # 25
        (-144.92, d26, None),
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

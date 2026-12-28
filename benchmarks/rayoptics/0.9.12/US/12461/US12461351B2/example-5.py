"""US12461351B2/example-5: zoom lens, 22 elements, 31.2 to 89.85 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (31.2, 1.51, 25.38, 0.8, 29.28, 9.29, 26.24),
    2: (49.8, 1.51, 16.55, 28.19, 8.15, 11.26, 18.0),
    3: (89.85, 1.51, 9.35, 55.59, 3.94, 2.12, 3.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.15159e-06, -1.41454e-10, 8.77973e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (516.54, 9.64, (1.54072, 47.2)),  # 1
        (-222.109, 0.2, None),
        (-373.732, 3.0, (1.64, 60.1)),
        (125.124, 29.41, None),
        (-132.505, 2.4, (1.7725, 49.6)),  # 5
        (263.081, 3.97, (1.92286, 18.9)),
        (1651.195, 1.37, None),
        (581.972, 7.62, (1.713, 53.9)),
        (-138.468, 0.3, None),
        (195.533, 2.5, (1.85478, 24.8)),  # 10
        (77.806, 12.48, (1.43875, 94.7)),
        (-241.835, 0.2, None),
        (75.207, 9.54, (1.713, 53.9)),
        (548.991, d14, None),
        (201.621, 1.5, (1.43875, 94.7)),  # 15
        (38.116, 5.5, None),
        (-764.821, 1.5, (1.65412, 39.7)),
        (40.468, 4.93, (1.85478, 24.8)),
        (119.528, 4.49, None),
        (-62.581, 1.5, (1.883, 40.8)),  # 20
        (-170.328, d21, None),
        (-63.927, 1.5, (1.497, 81.5)),
        (291.433, d23, None),
        (0.0, 1.38, None),  # 24: stop
        (86.002, 6.61, (1.95375, 32.3)),  # 25
        (-214.142, d26, None),
        (68.275, 1.5, (1.85478, 24.8)),
        (29.252, 11.55, (1.43875, 94.7)),
        (-1316.992, 0.2, None),
        (136.41, 7.78, (1.53775, 74.7)),  # 30
        (-65.565, 3.18, None),
        (-41.581, 1.5, (1.67983, 31.6)),
        (50.29, 15.34, (1.85721, 42.6)),
        (-53.432, 0.19, None),
        (51.61, 10.9, (1.89286, 20.4)),  # 35
        (-52.319, 1.3, (1.85478, 24.8)),
        (29.154, 2.61, None),
        (45.307, 5.31, (1.51815, 78.9)),
        (242.768, 42.4, None),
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

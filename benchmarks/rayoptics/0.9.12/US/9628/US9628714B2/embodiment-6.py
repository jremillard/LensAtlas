"""US9628714B2/embodiment-6: zoom lens, 7 elements, 5.36 to 25.21 mm, f/2.06 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12
    1: (5.36, 2.06, 36.61, 18.78, 0.3, 4.51),
    2: (15.28, 5.0, 14.6, 4.29, 0.05, 16.73),
    3: (25.21, 6.1, 8.97, 1.41, -0.2, 28.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.6888e-04, 3.88233e-06, -4.33771e-08, 1.8277e-10),
    2: (-2.03052, 4.27922e-04, -4.17442e-06, 1.23794e-07, -1.62488e-09),
    6: (-0.408747, -4.73185e-05, -1.46451e-06, 0.0, 0.0),
    7: (406.53, 1.60052e-05, -1.50489e-07, 0.0, 0.0),
    12: (89.9077, -1.37437e-04, -1.36274e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d5, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (10240.325, 0.9, (1.84954, 40.1)),  # 1
        (6.228, 2.99, None),
        (13.714, 1.75, (1.92286, 18.9)),
        (34.779, d4, None),
        (0.0, d5, None),  # 5: stop
        (7.354, 2.5, (1.7433, 49.3)),
        (328.278, 0.2, None),
        (5.806, 1.86, (1.4586, 90.2)),
        (27.018, 1.01, (2.0033, 28.3)),
        (3.939, 1.03, None),  # 10
        (11.099, 1.7, (1.6935, 53.2)),
        (-30.369, d12, None),
        (19.685, 1.7, (1.6968, 55.5)),
        (-1559.414, 3.55, None),
        (0.0, 1.05, (1.51633, 64.1)),  # 15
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

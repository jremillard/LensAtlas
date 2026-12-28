"""US9261681B2/example-1: zoom lens, 8 elements, 3.31 to 18.8 mm, f/2.88 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.31, 2.88, 44.91, 16.15, 0.62, 1.5, 3.89),
    2: (11.16, 4.48, 19.14, 1.98, 8.44, 3.48, 3.88),
    3: (18.8, 6.08, 11.65, 0.58, 6.39, 16.52, 2.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (151338.0, -1.33516e-04, 3.51307e-06, -5.01105e-08, 2.20144e-10),
    2: (-1.72475, 9.94393e-04, -1.46006e-05, 3.45252e-07, -6.58326e-09),
    6: (-0.255243, -2.33933e-04, -1.78897e-05, 1.09226e-06, -2.27316e-07),
    7: (18225.9, 4.90919e-04, -1.22588e-05, 2.72619e-07, -2.89005e-07),
    12: (0.131694, -6.89502e-05, -3.6168e-05, 7.53195e-07, 1.75191e-07),
    17: (6.83058, 6.15048e-04, -3.47958e-05, 1.53231e-06, -2.54684e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2940.699, 0.7, (1.85135, 40.1)),  # 1
        (4.543, 2.54, None),
        (10.119, 1.43, (2.14352, 17.8)),
        (18.277, d4, None),
        (0.0, -0.3, None),  # 5
        (6.746, 1.77, (1.83441, 37.3)),
        (-557.913, 0.2, None),
        (7.155, 0.89, (1.497, 81.5)),
        (24.219, 0.4, (1.92286, 20.9)),
        (4.892, 0.99, None),  # 10
        (-30.288, 1.02, (1.55332, 71.7)),
        (-5.89, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (23.136, 0.7, (1.48749, 70.2)),
        (11.048, d15, None),  # 15
        (19.158, 1.68, (1.58313, 59.4)),
        (-22.2, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.3, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

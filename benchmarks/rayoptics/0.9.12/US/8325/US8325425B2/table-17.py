"""US8325425B2/table-17: zoom lens, 8 elements, 5.538 to 36.225 mm, f/3.29 to 5.8. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.5377, 3.2949, 37.8649, 0.5, 16.2704, 3.8899, 4.8791, 0.511974),
    2: (14.1127, 3.8442, None, 11.0956, 5.0362, 4.839, 7.0627, 0.52752),
    3: (36.2248, 5.79699, None, 19.1926, 1.45, 17.2154, 2.6761, 0.52445),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.38654e-04, -2.03482e-06, 1.30075e-08, 0.0),
    5: (-2.38369, 1.55078e-03, -1.46113e-05, 2.67367e-07, -2.02236e-09),
    9: (-0.410236, 2.0227e-05, 2.52654e-05, -7.12069e-06, 8.11753e-07),
    14: (0.0, 5.64788e-05, 4.75905e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.3139, 0.8, (1.92286, 20.9)),  # 1
        (18.37307, 2.9, (1.7725, 49.6)),
        (127.0912, d3, None),
        (-72.33967, 0.95, (1.85976, 40.6)),
        (5.53361, 1.5088, None),  # 5
        (8.10144, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.58126, 2.45, (1.80139, 45.4)),
        (12.89458, 0.5, (1.92286, 20.9)),  # 10
        (4.09435, 0.48, None),
        (12.11282, 1.5, (1.8042, 46.5)),
        (-29.99816, d13, None),
        (16.30826, 1.7, (1.8208, 42.7)),
        (-204.4906, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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

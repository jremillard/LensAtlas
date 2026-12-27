"""US8325425B2/table-8: zoom lens, 8 elements, 6.798 to 44.474 mm, f/3.4 to 4.59. RayOptics 0.9.12.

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
    1: (6.7983, 3.40234, 32.053, 0.6, 14.7539, 2.5571, 7.6688, 0.502632),
    2: (17.3294, 3.91077, None, 11.2009, 5.4351, 3.2145, 9.7429, 0.527282),
    3: (44.4739, 4.59471, None, 20.8199, 1.45, 13.2, 2.5063, 0.503368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.27928e-06, 3.00081e-10, 0.0, 0.0),
    4: (0.0, 5.20294e-05, -4.16769e-08, 0.0, 0.0),
    5: (-2.47053, 2.06679e-03, -2.74077e-05, 6.95651e-07, -4.23395e-09),
    9: (-0.461701, 8.60229e-05, 2.31646e-05, -4.52966e-06, 4.13883e-07),
    14: (0.0, 2.57276e-05, 3.06354e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.11164, 0.8, (2.0017, 20.6)),  # 1
        (15.12358, 2.5, (1.8042, 46.5)),
        (88.24478, d3, None),
        (-69.21321, 1.0, (1.85976, 40.6)),
        (4.93236, 1.0957, None),  # 5
        (7.22589, 1.7, (2.0017, 20.6)),
        (14.3527, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.94313, 2.1, (1.77377, 47.2)),
        (10.82877, 0.8, (1.92286, 20.9)),  # 10
        (4.47121, 0.5, None),
        (11.90782, 1.5, (1.8042, 46.5)),
        (-39.79054, d13, None),
        (20.42889, 1.8, (1.8042, 46.5)),
        (-248.534, d15, None),  # 15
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

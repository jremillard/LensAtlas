"""US9377606B2/example-3: zoom lens, 14 elements, 9.5 to 21.31 mm, f/4.4 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d21, d23, d26
    1: (9.5, 4.4, 55.12, 26.64, 0.5, 2.2, 37.3),
    2: (15.2, 5.08, 41.88, 9.54, 1.07, 1.43, 48.94),
    3: (21.31, 5.8, 32.6, 1.29, 1.74, 0.58, 60.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.81397, 1.78033e-05, -6.0578e-09, -5.40009e-11, 8.31988e-14, -1.6486e-17),
    4: (-0.372017, -1.05015e-05, 3.69314e-08, 1.4499e-09, -1.71363e-11, 2.40573e-14),
    26: (0.0, -1.2331e-05, -4.96373e-07, 1.19352e-08, -5.80436e-10, 5.32465e-12),
}  # fmt: skip


def rows(d10, d21, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.304, 1.7, (1.804, 46.6)),  # 1
        (19.433, 0.2, None),
        (19.433, 2.3, (1.52996, 55.8)),
        (12.025, 11.34, None),
        (25.935, 0.9, (1.7725, 49.6)),  # 5
        (12.88, 8.02, None),
        (-19.426, 0.8, (1.59522, 67.7)),
        (-85.193, 0.15, None),
        (56.6, 3.28, (1.72047, 34.7)),
        (-49.434, d10, None),  # 10
        (-211.721, 1.73, (1.48749, 70.2)),
        (-29.805, 1.07, None),
        (22.774, 0.7, (1.91082, 35.3)),
        (9.661, 3.64, (1.58144, 40.8)),
        (-58.601, 3.21, None),  # 15
        (0.0, 3.19, None),  # 16: stop
        (-27.572, 0.7, (1.83481, 42.7)),
        (11.105, 3.57, (1.71736, 29.5)),
        (-31.515, 0.15, None),
        (21.783, 3.76, (1.497, 81.5)),  # 20
        (-17.267, d21, None),
        (-45.767, 0.6, (1.91082, 35.3)),
        (49.785, d23, None),
        (105.075, 0.7, (1.91082, 35.3)),
        (12.506, 5.05, (1.4971, 81.6)),  # 25
        (-14.235, d26, None),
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

"""US9946054B2/example-7: zoom lens, 14 elements, 3.69 to 250 mm, f/3.5 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d22, d25
    1: (3.69, 3.5, 40.73, 0.76, 32.26, 18.16, 3.79, 3.61, 10.39),
    2: (30.39, 4.5, 7.27, 47.5, 1.95, 9.65, 9.61, 10.39, 19.45),
    3: (250.0, 5.88, 0.89, 75.59, 2.3, 0.45, 13.31, 23.56, 7.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.75754e-05, 2.72897e-07, -1.65454e-09),
    13: (0.460947, -9.93967e-05, -1.75955e-06, -1.07588e-08),
    14: (0.0, 7.67867e-05, -1.79385e-06, 4.70185e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d22, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.397, 1.45, (1.91082, 35.3)),  # 1
        (51.66, 5.65, (1.497, 81.5)),
        (-1354.043, 0.05, None),
        (50.644, 4.36, (1.43875, 94.9)),
        (240.463, d5, None),  # 5
        (214.814, 0.75, (1.83481, 42.7)),
        (8.494, 5.44, None),
        (-20.911, 0.5, (1.88202, 37.2)),
        (37.005, 0.16, None),
        (24.128, 2.25, (1.95906, 17.5)),  # 10
        (-101.151, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.776, 2.56, (1.59201, 67)),
        (92.245, 1.38, None),
        (19.755, 0.5, (1.83481, 42.7)),  # 15
        (11.692, 0.23, None),
        (15.143, 0.5, (1.883, 40.8)),
        (9.198, 2.92, (1.497, 81.5)),
        (-16.681, d19, None),
        (-316.197, 0.5, (1.83481, 42.7)),  # 20
        (10.864, 1.34, (1.5927, 35.3)),
        (26.493, d22, None),
        (22.151, 2.98, (1.6968, 55.5)),
        (-16.075, 0.5, (2.00069, 25.5)),
        (-29.742, d25, None),  # 25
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

"""US11137583B2/example-2: zoom lens, 7 elements, 18.6 to 53.35 mm, f/3.63 to 5.88. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16
    1: (18.6, 3.63, 36.29, 46.41, 38.39),
    2: (34.0, 5.88, 21.89, 15.78, 55.11),
    3: (53.35, 5.88, 14.36, 2.36, 76.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -6.25403e-05, 3.71513e-07, -3.02162e-09, 1.14069e-11, -1.76153e-14),
    4: (-0.412921, -8.34139e-05, 4.54675e-07, -4.77398e-09, 2.1033e-11, -3.88298e-14),
    12: (0.0, -1.21499e-04, -7.49459e-07, -1.74915e-08, 6.85768e-10, -4.95317e-12),
    13: (0.0, -3.14317e-05, -7.50425e-07, -1.05703e-08, 5.5178e-10, -4.20985e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-382.346, 1.3, (1.60311, 60.6)),  # 1
        (21.029, 1.5, None),
        (18.152, 2.0, (1.5311, 55.9)),
        (13.043, 11.6, None),
        (29.859, 3.4, (1.84666, 23.8)),  # 5
        (42.351, d6, None),
        (0.0, 0.26, None),  # 7: stop
        (14.772, 7.0, (1.48749, 70.2)),
        (-65.066, 4.07, None),
        (-22.712, 0.55, (1.7859, 44.2)),  # 10
        (22.72, 0.34, None),
        (21.253, 1.56, (1.5311, 55.9)),
        (17.93, 0.14, None),
        (19.143, 6.07, (1.497, 81.5)),
        (-15.847, 5.71, None),  # 15
        (0.0, d16, None),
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

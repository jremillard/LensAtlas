"""US8243370B2/example-6: zoom lens, 7 elements, 6.18 to 21.84 mm, f/2.06 to 5.05. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.18, 2.06, 33.39, 16.8, 5.09, 3.48),
    2: (14.0, 3.62, 18.29, 5.02, 14.66, 3.46),
    3: (21.84, 5.05, 11.96, 1.68, 24.23, 3.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.41638e-04, 2.43499e-06, -1.08799e-08, -8.08848e-11),
    2: (-2.37809, 5.52232e-04, -9.41771e-06, 2.91509e-07, -3.62121e-09),
    7: (-0.268719, -9.9685e-05, -2.28406e-07, -1.65409e-08, -4.67934e-10),
    8: (3553.01, 6.20168e-05, -1.41413e-07, 3.03537e-08, -5.26369e-09),
    13: (-2.9722, -3.95134e-04, -5.34539e-06, -8.27917e-07, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-22050.281, 1.4, (1.84954, 40.1)),  # 1
        (6.673, 2.7, None),
        (12.573, 1.9, (1.94595, 18)),
        (24.746, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.4, None),
        (7.629, 3.0, (1.76753, 49.3)),
        (274.291, 0.33, None),
        (8.757, 1.55, (1.83481, 42.7)),
        (62.61, 0.85, (2.00069, 25.5)),  # 10
        (4.514, 1.25, None),
        (22.886, 3.1, (1.76753, 49.3)),
        (-22.652, 0.2, None),
        (0.0, d14, None),
        (20.375, 1.9, (1.60311, 60.6)),  # 15
        (-227.361, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.6, None),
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

"""US7961405B2/example-2: zoom lens, 7 elements, 4 to 23.45 mm, f/2.77 to 6.83. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (4.0, 2.77, 36.88, 16.23, 3.28, 3.2),
    2: (10.94, 4.46, 19.5, 4.08, 11.29, 3.12),
    3: (23.45, 6.83, 9.38, 0.35, 25.53, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (29.917, 6.18794e-05, 2.08972e-06, -4.02488e-08, 1.98523e-10),
    2: (-2.60102, 1.43378e-03, -1.99566e-05, 6.5708e-07, -1.044e-08),
    5: (-0.253141, -2.83935e-04, -6.04981e-06, 2.34633e-07, -1.61569e-08),
    14: (-7456.79, 2.3697e-04, -2.67527e-05, 1.27469e-06, -2.42672e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-61.685, 1.05, (1.84954, 40.1)),  # 1
        (5.583, 1.69, None),
        (9.252, 1.7, (1.92286, 18.9)),
        (19.812, d4, None),
        (5.838, 1.56, (1.84954, 40.1)),  # 5
        (63.668, 0.2, None),
        (7.781, 1.1, (1.6968, 55.5)),
        (-52.713, 0.4, (1.80518, 25.4)),
        (4.016, 0.82, None),
        (67.637, 0.9, (1.6968, 55.5)),  # 10
        (-15.129, 0.5, None),
        (0.0, 0.0, None),  # 12: stop
        (0.0, d13, None),
        (133.955, 1.7, (1.6935, 53.2)),
        (-18.619, d15, None),  # 15
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.4, None),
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

"""US12625353B2/example-5: zoom lens, 12 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19, d21
    1: (14.4, 4.1, 43.34, 15.56, 2.53, 2.87, 2.39),
    2: (20.14, 5.03, None, 8.28, 3.55, 3.74, 7.77),
    3: (29.1, 6.4, None, 1.0, 7.06, 2.89, 12.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.05129e-04, 1.14729e-06, -1.08302e-08),
    4: (0.0, -1.52229e-04, 7.52009e-07, -1.12431e-08),
    18: (0.0, 3.54205e-04, 6.63452e-06, -4.7274e-08),
    19: (0.0, 2.83084e-04, 3.72348e-06, -3.73362e-08),
}  # fmt: skip


def rows(d6, d15, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (177.461, 1.0, (1.7725, 49.6)),  # 1
        (10.149, 4.7, None),
        (2488.244, 2.5, (1.5311, 55.9)),
        (35.412, 0.48, None),
        (60.238, 3.41, (2.0509, 26.9)),  # 5
        (-118.172, d6, None),
        (123.77, 3.0, (1.48749, 70.2)),
        (-42.89, 2.49, None),
        (18.646, 2.92, (1.6968, 55.5)),
        (-16.758, 1.0, (1.90043, 37.4)),  # 10
        (-63.758, 1.98, None),
        (0.0, 4.06, None),  # 12: stop
        (27.377, 1.5, (1.83481, 42.7)),
        (8.44, 3.35, (1.497, 81.5)),
        (-27.234, d15, None),  # 15
        (-31.899, 1.0, (1.62588, 35.7)),
        (100.369, 1.33, None),
        (-9.441, 2.0, (1.5311, 55.9)),
        (-14.098, d19, None),
        (-234.28, 1.21, (1.83481, 42.7)),  # 20
        (-70.668, d21, None),
        (-124.344, 4.35, (1.7, 48.1)),
        (-25.845, 11.54, None),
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

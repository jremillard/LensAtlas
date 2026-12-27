"""US12265206B2/example-2: zoom lens, 10 elements, 4.92 to 22.64 mm, f/2.21 to 5.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (4.92, 2.21, 40.3, 15.24, 0.48),
    2: (13.78, 3.85, None, 3.01, 7.88),
    3: (22.64, 5.5, None, 0.35, 15.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.91818e-04, -1.64329e-05, -2.25232e-06, 1.37587e-08),
    9: (0.0, 7.93148e-05, 1.7723e-05, -4.22171e-06, 2.57401e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-47.768, 1.63, (2.001, 29.1)),  # 1
        (-17.897, 0.6, (1.90525, 35)),
        (9.046, 2.08, None),
        (-150.026, 0.45, (1.497, 81.5)),
        (9.573, 2.09, (2.0509, 26.9)),  # 5
        (42.132, d6, None),
        (0.0, 0.3, None),  # 7: stop
        (10.408, 1.7, (1.6935, 53.2)),
        (16.897, 0.15, None),
        (7.844, 3.78, (1.497, 81.5)),  # 10
        (-6.11, 0.28, None),
        (-9.386, 0.45, (1.95906, 17.5)),
        (-14.553, 1.69, None),
        (74.3, 3.18, (1.85025, 30.1)),
        (-19.106, 0.72, None),  # 15
        (-4.859, 0.45, (1.90366, 31.3)),
        (-29.6, d17, None),
        (34.035, 1.11, (1.92286, 18.9)),
        (-70.152, 0.9, None),
        (0.0, 0.5, (1.52, 61.4)),  # 20
        (0.0, 2.13, None),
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

"""US10095010B2/embodiment-8: zoom lens, 18 elements, 9.91 to 128.78 mm, f/2.85 to 4.6. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d9, d15, d16, d25, d28
    1: (9.91, 2.85, 33.05, 1.37, 4.46, 34.47, 11.29, 2.98, 17.18),
    2: (51.67, 4.1, 8.16, 24.01, 3.65, 12.64, 0.95, 14.38, 16.11),
    3: (128.78, 4.6, 3.29, 33.71, 4.64, 1.95, 0.95, 13.75, 16.75),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.52156e-05, 1.52174e-07, 1.30021e-09),
    11: (0.0, -7.82277e-05, 2.8531e-07, 7.8252e-10),
    17: (0.0, -9.01866e-06, -5.47165e-08, 3.07282e-10),
    18: (0.0, 2.16768e-05, -7.40304e-08, 4.56859e-10),
}  # fmt: skip


def rows(d7, d9, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (239.441, 1.73, (1.9165, 31.6)),  # 1
        (47.515, 6.63, (1.497, 81.5)),
        (-331.665, 0.15, None),
        (63.043, 3.3, (1.497, 81.5)),
        (1937.835, 0.13, None),  # 5
        (45.623, 3.48, (1.76385, 48.5)),
        (306.587, d7, None),
        (-144.621, 0.86, (1.83481, 42.7)),
        (13.998, d9, None),
        (-31.968, 0.95, (1.58313, 59.4)),  # 10
        (22.771, 2.94, None),
        (-20.484, 0.8, (1.43875, 94.9)),
        (-41.458, 0.11, None),
        (69.44, 1.69, (1.92286, 18.9)),
        (-77.197, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (18.267, 4.44, (1.58313, 59.4)),
        (-84.629, 3.85, None),
        (-196.103, 0.7, (1.834, 37.2)),
        (21.699, 0.45, None),  # 20
        (30.253, 3.54, (1.43875, 94.9)),
        (-25.349, 0.8, None),
        (19.304, 0.58, (1.95375, 32.3)),
        (13.881, 4.39, (1.48749, 70.2)),
        (-75.273, d25, None),  # 25
        (-124.442, 2.23, (1.84666, 23.8)),
        (-16.011, 0.58, (1.7859, 44.2)),
        (23.07, d28, None),
        (98.878, 5.07, (1.48749, 70.2)),
        (-16.186, 0.77, (2.00069, 25.5)),  # 30
        (-35.084, 0.17, None),
        (33.585, 4.49, (1.48749, 70.2)),
        (-35.391, 6.39, None),
        (0.0, 1.6, (1.51633, 64.1)),
        (0.0, 6.79, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

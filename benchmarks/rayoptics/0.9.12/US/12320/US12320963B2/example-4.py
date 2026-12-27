"""US12320963B2/example-4: zoom lens, 16 elements, 15.45 to 33.95 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d9, d14, d18, d23, d26, d28
    1: (15.45, 2.91, 51.37, 38.59, 0.5, 1.64, 8.3, 1.4, 6.53, 2.71),
    2: (25.03, 2.91, None, 12.29, 3.59, 3.26, 3.2, 1.44, 8.68, 12.16),
    3: (33.95, 2.91, None, 2.42, 4.63, 3.73, 1.3, 2.33, 6.05, 25.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.41959e-05, -7.81904e-08, 3.46364e-10, -1.01509e-12, 1.45953e-15, -7.3005e-19),
    4: (-0.636442, 1.55368e-05, -1.1208e-07, 5.29838e-10, -1.99889e-12, 2.59583e-15, -2.64013e-19),
    22: (0.0, -6.99798e-06, -1.1368e-08, 1.53877e-11, -1.10382e-13, -4.97644e-16, 0.0),
    23: (0.0, 2.44559e-05, -8.82874e-08, 1.95669e-10, -1.85265e-13, -1.18827e-15, 0.0),
    27: (0.0, 5.05507e-05, -7.34842e-07, 4.77038e-09, -1.90408e-11, 3.62227e-14, 0.0),
    28: (0.0, 5.77402e-05, -6.55664e-07, 4.27445e-09, -1.57305e-11, 2.69924e-14, 0.0),
}  # fmt: skip


def rows(d8, d9, d14, d18, d23, d26, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.215, 1.7, (1.76385, 48.5)),  # 1
        (21.428, 5.17, None),
        (31.249, 2.3, (1.58313, 59.4)),
        (15.909, 12.89, None),
        (-42.876, 1.0, (1.43875, 94.7)),  # 5
        (106.477, 0.2, None),
        (45.553, 4.49, (1.834, 37.2)),
        (-634.66, d8, None),
        (0.0, d9, None),  # 9: stop
        (52.261, 2.46, (1.72916, 54.7)),  # 10
        (263.265, 0.15, None),
        (31.91, 0.9, (1.95375, 32.3)),
        (17.077, 8.89, (1.58267, 46.4)),
        (-117.291, d14, None),
        (-91.733, 0.7, (1.72047, 34.7)),  # 15
        (27.559, 2.96, (2.00069, 25.5)),
        (64.329, 2.0, None),
        (0.0, d18, None),
        (32.406, 0.9, (1.83481, 42.7)),
        (17.852, 8.12, (1.43875, 94.7)),  # 20
        (-123.183, 0.2, None),
        (33.004, 9.54, (1.497, 81.5)),
        (-23.827, d23, None),
        (4131.745, 2.01, (2.00069, 25.5)),
        (-88.248, 0.75, (1.72047, 34.7)),  # 25
        (31.864, d26, None),
        (-166.689, 1.6, (1.854, 40.4)),
        (82.15, d28, None),
        (595.501, 5.92, (1.497, 81.5)),
        (-50.768, 15.11, None),  # 30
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

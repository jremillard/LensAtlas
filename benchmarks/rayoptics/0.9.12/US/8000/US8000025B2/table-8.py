"""US8000025B2/table-8: zoom lens, 12 elements, 4.312 to 48.243 mm, f/3.31 to 5.09. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3124, 3.3096, 42.315, 0.2933, 15.666, 3.7319, 3.9651, 0.883091),
    2: (13.8547, 4.32516, None, 8.9188, 4.8668, 3.4974, 8.7248, 0.876014),
    3: (48.243, 5.09038, None, 18.9576, 1.0, 12.5238, 2.7722, 0.87579),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.219356, -1.73329e-03, -2.48089e-04, 8.95636e-05, -3.13611e-05, 5.3225e-06, -4.61271e-07, 1.57929e-08),
    20: (0.0, -7.99466e-04, 7.92292e-05, -9.47263e-06, 1.69393e-07, 1.30494e-08, -4.31627e-10, 0.0),
    21: (0.0, -8.52004e-04, 8.93019e-05, -1.40262e-05, 7.55766e-07, -2.22435e-08, 3.91141e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.98, 0.75, (1.84666, 23.8)),  # 1
        (19.75, 0.01, (1.56732, 42.8)),
        (19.75, 2.87, (1.497, 81.6)),
        (113.52, 0.15, None),
        (20.593, 2.172, (1.72916, 54.7)),  # 5
        (66.928, d6, None),
        (42.416, 0.4, (1.883, 40.8)),
        (5.219, 2.865, None),
        (-26.305, 0.4, (1.72916, 54.7)),
        (11.777, 0.414, None),  # 10
        (9.858, 1.611, (1.92286, 20.9)),
        (50.775, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.345, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.14, 1.399, (1.80359, 40.8)),
        (28.067, 0.01, (1.56732, 42.8)),
        (28.067, 0.4, (1.84666, 23.8)),
        (5.124, d19, None),
        (11.584, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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

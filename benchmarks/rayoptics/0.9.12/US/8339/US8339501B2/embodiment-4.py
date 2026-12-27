"""US8339501B2/embodiment-4: zoom lens, 18 elements, 4.6 to 169.998 mm, f/2.94 to 6.3. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d17, d26, d30, d32
    1: (4.6001, 2.9366, 43.5354, 0.4162, 33.5559, 3.0, 8.8581, 8.8718, 0.881574),
    2: (24.7213, 3.72365, None, 27.0211, 7.5227, 2.0, 13.0528, 19.3824, 0.878483),
    3: (169.9977, 6.30451, None, 45.361, 2.0021, 0.0, 41.1415, 1.0499, 0.940738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 1.86712e-04, -4.24505e-06, 7.40316e-08, -7.95536e-10, 3.30152e-12),
    10: (0.0, 1.81554e-04, -7.75409e-07, -1.18559e-07, 9.97285e-09, -1.88872e-10),
    19: (0.0, -7.74497e-05, 8.1324e-08, 1.67999e-09, 0.0, 0.0),
    27: (0.0, 1.88527e-06, 4.48423e-08, -7.98155e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d17, d26, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.533, 1.25, (1.85026, 32.3)),  # 1
        (47.161, 0.01, (1.56732, 42.8)),
        (47.161, 3.539, (1.497, 81.6)),
        (256.15, 0.15, None),
        (56.405, 3.451, (1.497, 81.6)),  # 5
        (-1968.13, 0.15, None),
        (40.443, 2.472, (1.618, 63.3)),
        (91.896, d8, None),
        (982.478, 1.2, (1.8047, 41)),
        (7.773, 4.636, None),  # 10
        (-19.808, 0.7, (1.8042, 46.5)),
        (19.265, 0.01, (1.56732, 42.8)),
        (19.265, 1.366, (1.92286, 20.9)),
        (71.216, 0.15, None),
        (21.259, 1.409, (1.92286, 20.9)),  # 15
        (93.16, d16, None),
        (0.0, d17, None),  # 17: stop
        (0.0, 1.2, None),
        (14.063, 1.779, (1.58332, 59.1)),
        (-62.979, 3.974, None),  # 20
        (22.99, 1.385, (1.60311, 60.7)),
        (-32.572, 0.01, (1.56732, 42.8)),
        (-32.572, 0.7, (1.8061, 33.3)),
        (14.2, 0.648, None),
        (291.329, 1.348, (1.497, 81.6)),  # 25
        (-16.757, d26, None),
        (23.035, 2.044, (1.60602, 57.4)),
        (-29.52, 0.01, (1.56732, 42.8)),
        (-29.52, 0.6, (1.71736, 29.5)),
        (-144.352, d30, None),  # 30
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d32, None),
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

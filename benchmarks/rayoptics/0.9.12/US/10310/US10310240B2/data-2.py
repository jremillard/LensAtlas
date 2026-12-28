"""US10310240B2/data-2: zoom lens, 12 elements, 4.2 to 41.91 mm, f/1.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d19, d21
    1: (4.2, 1.5, 52.7, 0.6, 54.38, 1.83, 2.47),
    2: (19.7, 2.43, 12.3, 30.43, 11.09, 5.46, 12.28),
    3: (41.91, 4.0, 5.96, 19.54, 1.8, 8.93, 28.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.275567, -2.87828e-05, -9.54766e-08, 3.17602e-10, -1.31061e-11),
    12: (0.0, 3.88153e-05, -4.3397e-08, -1.10005e-09, 0.0),
    17: (1.0143, -8.36334e-06, 4.75254e-08, 1.36509e-09, -9.95755e-12),
    20: (15335200.0, 1.72795e-04, -1.27453e-05, -1.76767e-07, 1.8343e-08),
    21: (0.0, 3.56843e-04, -1.46894e-05, -1.46892e-07, 1.50997e-08),
}  # fmt: skip


def rows(d2, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.86, 4.36, (1.60311, 60.6)),  # 1
        (71.433, d2, None),
        (44.163, 1.3, (1.8515, 40.8)),
        (14.618, 8.17, None),
        (1031.57, 0.95, (1.804, 46.6)),  # 5
        (39.093, 3.49, None),
        (-50.024, 0.8, (1.59522, 67.7)),
        (26.927, 2.54, (1.95906, 17.5)),
        (75.158, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (11.978, 5.21, (1.55332, 71.7)),
        (-80.936, 2.68, None),
        (28.283, 0.5, (1.8061, 33.3)),
        (11.645, 1.11, None),
        (16.198, 0.5, (2.00069, 25.5)),  # 15
        (12.302, 6.37, (1.55332, 71.7)),
        (-30.391, 0.54, None),
        (10.596, 2.52, (1.59522, 67.7)),
        (20.604, d19, None),
        (-14567.299, 0.5, (1.58313, 59.4)),  # 20
        (7.293, d21, None),
        (31.334, 2.25, (1.60311, 60.6)),
        (-17.897, 3.54, None),
        (0.0, 1.99, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

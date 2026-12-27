"""US9088724B2/example-2: zoom lens, 11 elements, 4.37 to 84.77 mm, f/3.11 to 6.69. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (4.37, 3.11, 41.425, 0.45, 22.12, 2.45, 6.79, 3.77),
    2: (18.81, 4.36, None, 10.27, 7.08, 7.19, 7.42, 3.15),
    3: (84.77, 6.69, None, 18.02, 0.54, 10.72, 11.66, 1.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.30273e-06, -4.71943e-08, -8.92165e-11, 0.0),
    4: (0.0, 6.58637e-06, -3.13826e-08, 1.81998e-10, 0.0),
    7: (0.0, 1.8246e-04, 4.29807e-06, -2.37813e-08, 0.0),
    10: (0.0, 6.5483e-05, 1.88605e-06, 0.0, 0.0),
    12: (0.0, -2.32743e-04, 1.71429e-06, -9.76141e-08, 1.87507e-08),
    13: (0.0, 3.8675e-04, -6.1244e-07, 1.67085e-07, 8.65302e-09),
    19: (0.0, 1.59977e-04, 7.15466e-06, 0.0, 0.0),
    23: (0.0, 1.00416e-03, -1.31391e-06, -3.62695e-07, 1.41161e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.596, 0.5, (2.0017, 20.6)),  # 1
        (16.496, 0.1, None),
        (14.964, 3.1, (1.72916, 54.68)),
        (-582.501, d4, None),
        (-127.826, 0.28, (1.883, 40.76)),  # 5
        (6.336, 2.4, None),
        (-12.366, 0.44, (1.7432, 49.34)),
        (13.831, 0.05, None),
        (11.67, 1.7, (1.94595, 17.98)),
        (-182.398, d10, None),  # 10
        (0.0, 0.66, None),  # 11: stop
        (6.065, 1.64, (1.58313, 59.38)),
        (-37.023, 0.3, None),
        (16.94, 1.0, (1.58313, 59.38)),
        (88.444, 0.1, None),  # 15
        (102.253, 0.3, (1.90366, 34)),
        (4.82, 0.1, None),
        (5.142, 1.87, (1.58313, 59.38)),
        (-15.863, d19, None),
        (362039.377, 0.5, (1.5311, 55.91)),  # 20
        (5.257, d21, None),
        (141.877, 2.5, (1.5311, 55.91)),
        (-6.454, d23, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

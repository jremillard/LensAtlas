"""US11221463B2/example-10: zoom lens, 13 elements, 8.12 to 24.5 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19, d23
    1: (8.12, 4.08, 57.335, 25.55, 25.31, 1.0, 15.78),
    2: (14.11, 4.08, None, 9.0, 14.52, 14.84, 16.98),
    3: (24.5, 4.08, None, 2.0, 4.93, 36.77, 20.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.92584e-05, -8.39791e-08, 5.75328e-11, -4.27366e-13),
    4: (-0.781, 1.70583e-05, 5.38913e-08, -1.73871e-09, 2.42852e-12),
    8: (0.0, -7.7525e-06, 9.15822e-08, 0.0, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    11: (0.0, -4.31833e-06, 4.1758e-08, -4.15153e-10, 0.0),
    12: (0.0, 1.64697e-05, -3.69696e-08, -9.62939e-10, 0.0),
    20: (0.0, 1.48594e-06, 3.10005e-08, 0.0, 0.0),
    21: (0.0, 1.01577e-05, 1.29864e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.655, 2.4, (1.7725, 49.6)),  # 1
        (18.253, 1.55, None),
        (20.505, 2.5, (1.7432, 49.34)),
        (10.549, 12.8, None),
        (-33.462, 1.8, (1.437, 95.1)),  # 5
        (35.22, 4.91, (1.90043, 37.37)),
        (-327.767, d7, None),
        (39.857, 2.1, (1.55332, 71.68)),
        (177.985, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (15.005, 6.27, (1.497, 81.54)),
        (-92.931, 2.41, None),
        (35.061, 2.08, (1.437, 95.1)),
        (260.524, 1.0, (1.816, 46.62)),
        (21.619, 0.6, None),  # 15
        (30.355, 4.53, (1.497, 81.61)),
        (-9.731, 0.9, (1.816, 46.62)),
        (17.803, 3.74, (1.54072, 47.23)),
        (-15.828, d19, None),
        (31.573, 4.8, (1.4971, 81.56)),  # 20
        (-59.56, 1.0, None),
        (-67.926, 1.5, (2.001, 29.13)),
        (-261.754, d23, None),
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

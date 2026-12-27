"""US7817347B2/example-10: zoom lens, 8 elements, 5.1 to 49.29 mm, f/4.12 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 4.12, 41.155, 0.3, 15.23, 6.24, 5.43),
    2: (14.79, 5.47, None, 8.98, 6.15, 9.07, 8.89),
    3: (49.29, 6.0, None, 20.04, 1.55, 15.52, 3.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.47118e-05, -3.04634e-08, 0.0, 0.0),
    4: (0.0, 1.14452e-03, -5.29437e-05, 1.02645e-06, -8.30318e-09),
    5: (0.0, 1.13134e-03, 3.28374e-05, -2.5648e-06, -1.82504e-08),
    8: (0.0, -3.14067e-04, -2.40621e-05, 4.11703e-07, -5.01045e-09),
    10: (0.0, -8.85261e-04, -2.50159e-05, -3.78209e-06, -7.30617e-08),
    11: (0.0, 8.40012e-04, -6.26357e-05, 2.56818e-06, -2.74502e-08),
    13: (0.0, 9.93954e-05, 8.05403e-05, 0.0, 0.0),
    14: (0.074, -9.22032e-05, 5.26721e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.897, 0.2, (2.0033, 28.27)),  # 1
        (14.779, 4.0, (1.43875, 94.93)),
        (-49.691, d3, None),
        (-31.866, 0.8, (1.85135, 40.1)),
        (5.725, 2.4, None),  # 5
        (-117.803, 1.6, (2.0017, 20.64)),
        (-10.489, 0.6, (1.7725, 49.6)),
        (-1044.801, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (4.258, 2.35, (1.43875, 94.93)),  # 10
        (-16.042, 0.1, None),
        (4.743, 0.7, (2.11753, 16.79)),
        (3.502, d13, None),
        (53.061, 1.6, (1.76802, 49.24)),
        (-53.202, d15, None),  # 15
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9042031B2/example-1: zoom lens, 12 elements, 5 to 69.97 mm, f/3.5 to 5.74. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24, d28
    1: (5.0, 3.5, 34.29, 0.8, 7.42, 18.5, 10.75, 5.94, 0.50476),
    2: (25.18, 5.07, 8.75, 13.48, 1.79, 3.2, 16.37, 15.62, 0.501648),
    3: (69.97, 5.74, 3.17, 20.8, 0.8, 0.5, 29.64, 5.05, 0.48806),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-474.765, 2.18876e-05, 0.0, 0.0),
    7: (0.0215394, -6.54389e-05, 0.0, 0.0),
    14: (-1.47175, 1.0378e-04, 7.69273e-07, 1.06577e-08),
    15: (178907.0, 2.60764e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.537, 1.1, (1.84666, 23.8)),  # 1
        (22.47, 4.0, (1.497, 81.5)),
        (228.496, 0.1, None),
        (25.888, 2.4, (1.7725, 49.6)),
        (124.99, d5, None),  # 5
        (-435.582, 1.05, (1.85135, 40.1)),
        (6.547, 3.81, None),
        (-14.224, 0.6, (1.883, 40.8)),
        (49.116, 0.1, None),
        (22.089, 1.5, (2.10205, 16.8)),  # 10
        (-79.831, d11, None),
        (0.0, 8.5, (1.834, 37.2)),
        (0.0, d13, None),
        (9.864, 2.3, (1.55332, 71.7)),
        (1571.669, 1.0, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (12.036, 0.6, (1.84666, 23.8)),
        (8.538, 1.71, None),
        (49.26, 2.1, (1.48749, 70.2)),
        (-9.072, 0.6, (1.883, 40.8)),  # 20
        (-14.067, d21, None),
        (16.357, 1.45, (1.48749, 70.2)),
        (-227.6, 0.7, (1.84666, 23.8)),
        (101.004, d24, None),
        (0.0, 0.3, (1.51633, 64.1)),  # 25
        (0.0, 1.6, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d28, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

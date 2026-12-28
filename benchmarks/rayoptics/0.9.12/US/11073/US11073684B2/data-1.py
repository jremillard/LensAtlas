"""US11073684B2/data-1: zoom lens, 11 elements, 17.52 to 58.59 mm, f/3.3 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d19, d21
    1: (17.52, 3.3, 29.71, 1.0, 22.16, 6.5, 1.35, 35.15),
    2: (35.37, 4.63, 15.79, 13.15, 8.55, 6.83, 0.91, 52.16),
    3: (58.59, 5.5, 9.69, 29.09, 3.81, 6.4, 0.78, 63.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.75383e-06, -2.99582e-08, -3.56889e-10),
    13: (0.0, -1.72486e-05, -3.11927e-09, -1.97961e-09),
    21: (0.0, 9.34164e-05, 2.72542e-07, 1.85157e-09),
}  # fmt: skip


def rows(d3, d9, d11, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.156, 1.8, (1.90366, 31.3)),  # 1
        (36.268, 7.54, (1.713, 53.9)),
        (-4672.434, d3, None),
        (59.69, 1.2, (1.83481, 42.7)),
        (11.796, 6.97, None),  # 5
        (-30.926, 1.1, (1.55332, 71.7)),
        (26.683, 0.3, None),
        (22.131, 3.21, (1.85478, 24.8)),
        (130.703, d9, None),
        (330.831, 1.9, (1.48749, 70.2)),  # 10
        (-41.976, d11, None),
        (0.0, 2.0, None),  # 12: stop
        (12.178, 5.65, (1.55332, 71.7)),
        (-32.945, 0.55, None),
        (-44.85, 1.0, (1.91082, 35.3)),  # 15
        (27.804, 3.05, None),
        (-306.745, 2.07, (1.59551, 39.2)),
        (-24.487, 0.75, (1.83481, 42.7)),
        (102.33, d19, None),
        (25.065, 2.34, (1.58313, 59.4)),  # 20
        (-51.815, d21, None),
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

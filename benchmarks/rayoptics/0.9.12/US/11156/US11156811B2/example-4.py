"""US11156811B2/example-4: zoom lens, 21 elements, 27.99 to 270 mm, f/4.12 to 6.49. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d30, d33, d36
    1: (27.99, 4.12, 35.27, 1.13, 25.1, 11.37, 5.53, 14.42, 13.41),
    2: (90.0, 5.4, 13.52, 37.33, 11.71, 3.81, 4.11, 15.83, 44.92),
    3: (270.0, 6.49, 4.58, 75.91, 3.08, 1.0, 1.51, 18.43, 62.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (0.0, -1.26782e-05, 5.43225e-10, 2.59098e-10, -1.99055e-12, 7.81368e-15),
    27: (0.0, 1.58893e-05, -1.36496e-08, 2.24824e-10, -1.69414e-12, 7.40113e-15),
}  # fmt: skip


def rows(d5, d14, d25, d30, d33, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.221, 1.9, (1.95375, 32.3)),  # 1
        (93.202, 7.24, (1.497, 81.5)),
        (-355.244, 0.15, None),
        (67.493, 5.57, (1.497, 81.5)),
        (207.841, d5, None),  # 5
        (263.549, 1.27, (1.83481, 42.7)),
        (22.022, 4.85, None),
        (-107.08, 1.15, (1.7725, 49.6)),
        (34.045, 2.35, (2.00069, 25.5)),
        (72.851, 0.2, None),  # 10
        (35.458, 3.47, (1.85478, 24.8)),
        (-679.829, 1.93, None),
        (-43.27, 1.05, (1.804, 46.6)),
        (195.764, d14, None),
        (0.0, 0.2, None),  # 15: stop
        (69.306, 2.8, (1.83481, 42.7)),
        (-74.038, 0.15, None),
        (31.94, 4.6, (1.497, 81.5)),
        (-33.745, 0.85, (2.001, 29.1)),
        (-99.038, 1.0, None),  # 20
        (867.877, 0.8, (2.001, 29.1)),
        (49.128, 2.28, None),
        (-39.363, 0.8, (1.48749, 70.2)),
        (43.763, 2.65, (2.00069, 25.5)),
        (-3496.878, d25, None),  # 25
        (37.033, 5.49, (1.58313, 59.4)),
        (-34.575, 0.16, None),
        (-257.276, 1.24, (2.00069, 25.5)),
        (42.403, 6.48, (1.48749, 70.2)),
        (-29.489, d30, None),  # 30
        (115.205, 2.12, (1.89286, 20.4)),
        (-2834.309, 0.9, (1.83481, 42.7)),
        (41.143, d33, None),
        (-62.297, 1.5, (1.91082, 35.3)),
        (28.301, 7.93, (1.78472, 25.7)),  # 35
        (-137.17, d36, None),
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

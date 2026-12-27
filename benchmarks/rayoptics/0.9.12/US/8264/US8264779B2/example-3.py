"""US8264779B2/example-3: zoom lens, 19 elements, 7.28 to 140.96 mm, f/1.85 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d22, d29, d34
    1: (7.28, 1.85, 41.95, 0.87, 36.09, 16.56, 1.15, 4.99, 12.12),
    2: (16.09, 2.7, None, 11.99, 22.94, 8.1, 11.63, 7.73, 8.9),
    3: (140.96, 4.0, None, 49.19, 1.98, 1.95, 1.55, 21.29, 13.33),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (0.182877, -8.57947e-06, -1.38135e-05, -1.65245e-06, -4.27904e-07, 1.25045e-07, -3.84416e-09, -2.07416e-09, 1.36653e-10, 1.14734e-11, -1.07214e-12),
    16: (-0.51157, 5.47182e-06, 4.40138e-06, 6.71041e-07, -8.37467e-08, 1.31884e-08, -5.95022e-10, -1.0982e-10, 1.15829e-11, 1.3195e-13, -3.43721e-14),
    18: (-8.62746, -6.57131e-06, 2.16703e-05, -1.04422e-07, -2.46714e-07, 1.68634e-08, 1.10837e-09, -1.11232e-10, 4.48143e-12, -1.03346e-12, 8.9679e-14),
    25: (13.9013, -7.51648e-06, 1.60279e-05, -1.04219e-06, 1.18476e-07, 4.81696e-09, 2.91433e-09, -1.51857e-09, 1.92628e-10, -5.70142e-12, -2.22005e-13),
    30: (-0.0892641, 1.7834e-05, -3.26602e-06, 1.2688e-07, 2.28668e-08, -3.73633e-09, 1.61469e-09, -2.29719e-10, 1.30041e-11, -2.83622e-14, -2.51607e-14),
}  # fmt: skip


def rows(d7, d14, d15, d22, d29, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.843, 1.7, (2.0033, 28.3)),  # 1
        (55.928, 5.6, (1.43875, 95)),
        (544.591, 0.1, None),
        (79.186, 3.1, (1.43875, 95)),
        (238.861, 0.1, None),  # 5
        (49.775, 4.8, (1.5924, 68.3)),
        (205.265, d7, None),
        (457.865, 0.85, (1.883, 40.8)),
        (12.503, 7.12, None),
        (-24.919, 2.2, (1.86148, 25.7)),  # 10
        (-15.733, 0.65, (1.741, 52.6)),
        (39.848, 1.04, None),
        (34.028, 2.65, (1.86148, 25.7)),
        (-169.406, d14, None),
        (0.0, d15, None),  # 15: stop
        (15.41, 4.5, (1.816, 46.6)),
        (87.904, 2.61, None),
        (30.799, 1.0, (2.0033, 28.3)),
        (12.349, 1.97, None),
        (16.547, 0.8, (1.80518, 25.4)),  # 20
        (13.888, 4.4, (1.497, 81.5)),
        (-36.826, d22, None),
        (-29.953, 0.9, (1.497, 81.5)),
        (22.628, 1.09, None),
        (100.776, 1.2, (1.94595, 18)),  # 25
        (312.627, 0.7, None),
        (38.905, 3.3, (1.497, 81.5)),
        (-18.789, 0.6, (1.834, 37.2)),
        (-31.308, d29, None),
        (30.108, 1.7, (1.48749, 70.2)),  # 30
        (62.273, 1.07, None),
        (59.714, 3.3, (1.497, 81.5)),
        (-23.46, 0.65, (1.834, 37.2)),
        (-47.254, d34, None),
        (0.0, 2.46, (1.51633, 64.1)),  # 35
        (0.0, 2.01, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

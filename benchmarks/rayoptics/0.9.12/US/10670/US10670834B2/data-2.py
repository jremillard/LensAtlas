"""US10670834B2/data-2: zoom lens, 21 elements, 24.7 to 67.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d41
    1: (24.7, 2.91, 41.21, 0.9, 4.32, 14.26, 7.84, 16.31),
    2: (44.35, 2.91, 26.0, 16.97, 5.96, 5.39, 3.15, 31.98),
    3: (67.9, 2.91, 17.67, 28.31, 6.21, 1.17, 1.54, 46.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.74742e-06, -1.55928e-09, 2.03209e-12, -4.46823e-15, 4.09239e-18),
    14: (0.0, -4.00221e-05, 2.69271e-07, -1.39051e-09, 3.86824e-12, -3.07238e-15),
    15: (0.0, -3.72813e-05, 2.66837e-07, -1.41507e-09, 4.29655e-12, -5.029e-15),
    28: (0.0, -1.9549e-05, -1.97181e-08, -5.56893e-11, 5.6381e-13, -1.30707e-15),
    39: (0.0, -4.60311e-06, -8.06725e-09, -1.36554e-11, 4.84124e-14, -2.11891e-16),
}  # fmt: skip


def rows(d5, d13, d15, d22, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (266.943, 2.0, (1.8081, 22.8)),  # 1
        (107.248, 5.2, (1.72916, 54.7)),
        (582.229, 0.15, None),
        (70.988, 5.77, (1.72916, 54.7)),
        (235.023, d5, None),  # 5
        (83.175, 1.7, (1.854, 40.4)),
        (19.439, 9.8, None),
        (-64.009, 1.35, (1.59522, 67.7)),
        (25.043, 0.0, None),
        (25.043, 7.0, (1.8081, 22.8)),  # 10
        (571.374, 2.1, None),
        (-43.459, 2.24, (1.64769, 33.8)),
        (-40.066, d13, None),
        (-42.596, 1.4, (1.7725, 49.6)),
        (-283.991, d15, None),  # 15
        (72.447, 4.13, (1.72916, 54.7)),
        (-113.883, 2.5, None),
        (0.0, 0.3, None),  # 18: stop
        (40.067, 6.13, (1.6968, 55.5)),
        (-144.33, 2.09, None),  # 20
        (-46.413, 1.35, (2.001, 29.1)),
        (274.541, d22, None),
        (0.0, -0.35, None),
        (55.123, 7.28, (1.59522, 67.7)),
        (-60.553, 0.15, None),  # 25
        (24.634, 8.33, (1.497, 81.5)),
        (-112.588, 0.15, None),
        (47.182, 1.3, (1.854, 40.4)),
        (15.1, 3.96, (1.497, 81.5)),
        (26.904, 2.61, None),  # 30
        (49.476, 1.55, (1.95906, 17.5)),
        (93.452, 0.9, (1.95375, 32.3)),
        (32.229, 3.3, None),
        (-62.042, 1.1, (2.001, 29.1)),
        (-100.985, 2.93, None),  # 35
        (207.275, 3.89, (1.48749, 70.2)),
        (-55.93, 2.61, None),
        (-26.377, 1.73, (1.58313, 59.4)),
        (-63.015, 0.15, None),
        (-822.23, 3.48, (2.00069, 25.5)),  # 40
        (-67.577, d41, None),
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

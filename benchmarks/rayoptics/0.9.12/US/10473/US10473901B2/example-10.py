"""US10473901B2/example-10: zoom lens, 21 elements, 24.77 to 67.84 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d27, d35, d38
    1: (24.77, 2.9, 42.2, 48.968, 1.3, 19.311, 1.5, 40.315),
    2: (47.5, 2.9, None, 12.51, 17.853, 9.731, 10.287, 40.322),
    3: (67.84, 2.9, None, 1.8, 29.355, 1.9, 19.851, 40.381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0673, 2.59588e-06, 7.45638e-10, -2.1047e-14, 3.51745e-16),
    10: (0.0, -4e-07, 0.0, 0.0, 0.0),
    24: (-5.1088, 5.35515e-07, 2.05353e-09, 0.0, 0.0),
    28: (-2.1046, 3.84373e-06, -4.29919e-09, 3.81283e-12, 0.0),
    35: (0.0, 5.16409e-06, 2e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d18, d27, d35, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (179.73529, 2.88, (1.74389, 49.5)),  # 1
        (28.0, 13.314, None),
        (-709.59863, 2.295, (1.80518, 25.4)),
        (-228.05154, 2.1, (1.765, 49.5)),
        (90.21469, 0.2, None),  # 5
        (56.0002, 4.396, (2.001, 29.1)),
        (96.29881, d7, None),
        (96.54068, 2.84, (1.603, 65.4)),
        (715.47283, 0.2, None),
        (57.08059, 3.395, (1.6968, 55.5)),  # 10
        (181.18928, 5.604, None),
        (98.04986, 3.261, (1.59319, 67.9)),
        (-796.91447, 1.45, (1.76182, 26.6)),
        (41.753, 1.983, None),
        (73.03256, 3.63, (1.741, 52.8)),  # 15
        (-3863.6661, 7.185, None),
        (58.7927, 5.01, (1.804, 46.6)),
        (-393.67543, d18, None),
        (0.0, 1.54, None),  # 19: stop
        (-142.34068, 1.2, (1.816, 46.6)),  # 20
        (35.05467, 1.301, None),
        (38.87328, 2.715, (1.902, 25.3)),
        (117.88926, 2.232, None),
        (-118.17706, 1.2, (1.73231, 53.2)),
        (44.69744, 1.03, None),  # 25
        (52.10387, 2.485, (1.902, 25.3)),
        (195.76461, d27, None),
        (71.27465, 4.998, (1.49782, 82.6)),
        (-102.88416, 0.1, None),
        (91.68269, 1.2, (1.90366, 31.3)),  # 30
        (52.62629, 6.605, (1.603, 65.4)),
        (-69.88439, 0.2, None),
        (3314.7751, 4.235, (1.59319, 67.9)),
        (-54.08421, 1.2, (1.785, 26.2)),
        (216.08233, d35, None),  # 35
        (56.19817, 3.548, (1.618, 63.3)),
        (210.95097, 1.2, (1.834, 37.2)),
        (84.0, d38, None),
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

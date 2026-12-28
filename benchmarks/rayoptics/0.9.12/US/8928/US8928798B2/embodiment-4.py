"""US8928798B2/embodiment-4: zoom lens, 29 elements, 8.7 to 783 mm, f/1.84 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d10, d18, d28, d31
    1: (8.7, 1.84, 32.3, 2.78, 275.8, 5.0, 5.75),
    2: (300.95, 1.85, 1.05, 179.48, 51.99, 47.27, 10.6),
    3: (783.0, 4.0, 0.4, 188.78, 7.27, 69.41, 23.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-33.1784, 4.85819e-07, 3.51789e-10, -1.68716e-12, 3.64808e-15, -3.07339e-18),
    23: (0.0, 5.84293e-07, -4.01038e-10, 6.53077e-14, -3.78907e-17, 1.56357e-20),
    28: (0.0, 1.11803e-06, 5.84301e-10, 6.92895e-14, -1.1053e-16, 1.45955e-19),
}  # fmt: skip


def rows(d10, d18, d28, d31):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4913.814, 6.0, (1.834, 37.2)),  # 1
        (360.389, 2.5, None),
        (376.37, 23.1, (1.43387, 95.1)),
        (-689.861, 25.0, None),
        (333.921, 23.8, (1.43387, 95.1)),  # 5
        (-938.93, 0.1, None),
        (241.759, 16.6, (1.43387, 95.1)),
        (723.005, 1.73, None),
        (193.694, 14.9, (1.497, 81.5)),
        (384.161, d10, None),  # 10
        (-158.566, 2.2, (2.0033, 28.3)),
        (46.861, 9.2, None),
        (-52.898, 1.45, (1.816, 46.6)),
        (104.705, 1.3, None),
        (113.759, 6.05, (1.95906, 17.5)),  # 15
        (-93.566, 0.2, None),
        (-184.255, 1.9, (1.72916, 54.7)),
        (890.239, d18, None),
        (66.065, 13.1, (1.497, 81.5)),
        (1879.479, 0.1, None),  # 20
        (83.098, 2.0, (1.80518, 25.4)),
        (70.716, 10.0, (1.497, 81.5)),
        (470.946, 0.1, None),
        (315.071, 2.0, (1.76182, 26.5)),
        (96.469, 9.8, (1.43875, 94.9)),  # 25
        (-339.388, 0.75, None),
        (172.661, 5.45, (1.497, 81.5)),
        (-216.299, d28, None),
        (131.508, 5.21, (1.80809, 22.8)),
        (-96.0, 1.4, (1.883, 40.8)),  # 30
        (48.331, d31, None),
        (0.0, 5.0, None),  # 32: stop
        (-5810.445, 1.4, (1.883, 40.8)),
        (111.361, 0.2, None),
        (41.386, 3.05, (1.84666, 23.8)),  # 35
        (101.744, 7.0, None),
        (-39.026, 1.4, (1.85026, 32.3)),
        (-525.882, 2.0, None),
        (-81.335, 3.61, (1.84666, 23.8)),
        (-33.597, 1.8, (1.7859, 44.2)),  # 40
        (-119.74, 1.0, None),
        (0.0, 14.89, (1.67003, 47.2)),
        (-73.127, 5.5, None),
        (-87.926, 3.53, (1.48749, 70.2)),
        (-38.785, 0.7, None),  # 45
        (279.862, 1.6, (1.8, 29.8)),
        (35.733, 5.24, (1.48749, 70.2)),
        (-128.445, 0.2, None),
        (-275.505, 4.65, (1.51823, 58.9)),
        (-30.567, 1.6, (1.834, 37.2)),  # 50
        (-57.078, 0.2, None),
        (43.842, 3.86, (1.48749, 70.2)),
        (23531.071, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 55
        (0.0, 10.0, None),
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

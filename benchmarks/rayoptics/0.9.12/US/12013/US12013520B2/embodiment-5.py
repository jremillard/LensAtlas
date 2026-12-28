"""US12013520B2/embodiment-5: zoom lens, 23 elements, 4.8 to 90.38 mm, f/1.9 to 3.2. RayOptics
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
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d15, d22, d25, d31
    1: (4.8, 1.9, 48.88, 0.65, 44.54, 10.91, 47.34),
    2: (25.0, 1.9, 12.41, 44.48, 4.58, 14.81, 39.56),
    3: (90.38, 3.2, 3.48, 57.54, 5.04, 1.4, 39.46),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.985865, 1.65055e-06, 2.72984e-10, -1.59912e-12, 2.05384e-15, -1.33531e-18, 4.3844e-22, -5.74605e-26),
    8: (0.0856393, 1.27638e-06, 3.56375e-11, -2.61085e-13, 3.19591e-16, -6.2208e-19, 5.76595e-22, -1.9781e-25),
    16: (1.69447, 3.33697e-06, -1.25011e-07, 3.09929e-09, -3.56479e-11, 1.65108e-13, -3.63283e-19, -1.48745e-18),
    27: (-1.99815, -2.91474e-06, 1.06023e-09, -8.06391e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d22, d25, d31):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (497.603, 2.7, (1.8919, 37.1)),  # 1
        (35.568, 24.01, None),
        (-113.755, 2.1, (1.73364, 38.8)),
        (5514.945, 0.59, None),
        (87.558, 4.0, (1.89286, 20.4)),  # 5
        (155.426, 2.13, None),
        (96.933, 11.3, (1.497, 81.5)),
        (-125.033, 7.13, None),
        (119.003, 2.0, (1.85025, 30.1)),
        (48.605, 15.11, (1.43875, 94.7)),  # 10
        (-623.349, 0.3, None),
        (211.103, 12.49, (1.43387, 95.1)),
        (-64.747, 0.29, None),
        (81.91, 7.22, (1.76385, 48.5)),
        (4050.416, d15, None),  # 15
        (153.959, 0.95, (2.001, 29.1)),
        (17.223, 4.17, None),
        (-83.406, 7.12, (1.85896, 22.7)),
        (-12.289, 0.7, (1.883, 40.8)),
        (126.476, 0.3, None),  # 20
        (28.59, 2.29, (1.6398, 34.5)),
        (62.731, d22, None),
        (-30.338, 0.8, (1.755, 52.3)),
        (35.221, 2.87, (1.85478, 24.8)),
        (407.264, d25, None),  # 25
        (0.0, 1.0, None),  # 26: stop
        (132.941, 5.69, (1.6993, 51.1)),
        (-42.957, 0.19, None),
        (35.394, 6.58, (1.59551, 39.2)),
        (-74.887, 1.0, (2.001, 29.1)),  # 30
        (94.767, d31, None),
        (1829.439, 3.42, (1.74077, 27.8)),
        (-51.54, 1.07, None),
        (1356.191, 0.9, (1.883, 40.8)),
        (25.728, 6.01, (1.51823, 58.9)),  # 35
        (-307.606, 0.2, None),
        (30.486, 9.07, (1.43875, 94.7)),
        (-29.448, 0.9, (2.001, 29.1)),
        (-246.965, 0.2, None),
        (55.73, 5.69, (1.48749, 70.2)),  # 40
        (-47.154, 4.0, None),
        (0.0, 33.0, (1.60859, 45.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.41, None),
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

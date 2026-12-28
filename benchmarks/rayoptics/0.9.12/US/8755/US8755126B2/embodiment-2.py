"""US8755126B2/embodiment-2: zoom lens, 28 elements, 8.5 to 850 mm, f/1.85 to 4.4. RayOptics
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
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d10, d15, d18, d27
    1: (8.5, 1.85, 32.91, 2.94, 31.49, 250.22, 3.0),
    2: (85.0, 1.85, 3.7, 148.23, 19.01, 89.43, 30.97),
    3: (850.0, 4.4, 0.37, 197.14, 30.0, 2.2, 58.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 3.34324e-07, 1.67264e-10, -1.08493e-12, 2.02231e-15, -1.34075e-18),
    20: (-16.5695, -4.04553e-07, 1.97577e-10, -6.53791e-14, 2.42904e-17, -5.25875e-21),
    26: (117.483, 3.98604e-08, -2.31833e-10, 9.49033e-14, -1.4352e-17, -2.00365e-20),
}  # fmt: skip


def rows(d10, d15, d18, d27):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7000.0, 6.0, (1.834, 37.2)),  # 1
        (355.689, 2.11, None),
        (358.331, 26.47, (1.43387, 95.1)),
        (-618.379, 25.89, None),
        (356.821, 20.91, (1.43387, 95.1)),  # 5
        (-1329.433, 0.25, None),
        (236.536, 19.07, (1.43387, 95.1)),
        (1070.694, 1.2, None),
        (205.936, 12.71, (1.497, 81.5)),
        (378.914, d10, None),  # 10
        (-2273.125, 2.2, (2.0033, 28.3)),
        (49.262, 9.71, None),
        (-88.036, 1.4, (1.883, 40.8)),
        (51.969, 7.67, (1.95906, 17.5)),
        (-459.266, d15, None),  # 15
        (-115.354, 1.4, (1.834, 37.2)),
        (105.644, 4.25, (1.92286, 18.9)),
        (952.225, d18, None),
        (305.884, 11.18, (1.60311, 60.6)),
        (-140.794, 0.5, None),  # 20
        (104.878, 12.66, (1.59201, 67)),
        (-391.835, 0.2, None),
        (118.906, 2.5, (1.84666, 23.8)),
        (57.325, 17.97, (1.43875, 94.9)),
        (-443.118, 0.65, None),  # 25
        (459.962, 5.39, (1.60311, 60.6)),
        (-620.084, d27, None),
        (0.0, 1.3, None),  # 28: stop
        (-981.746, 1.4, (1.883, 40.8)),
        (52.609, 4.18, (1.80518, 25.4)),  # 30
        (4947.801, 4.5, None),
        (-64.379, 1.85, (1.816, 46.6)),
        (75.378, 1.22, None),
        (36.566, 4.06, (1.80809, 22.8)),
        (203.197, 4.15, None),  # 35
        (-150.964, 1.58, (1.883, 40.8)),
        (67.008, 10.0, None),
        (-125.315, 1.91, (1.71736, 29.5)),
        (76.114, 15.0, (1.6516, 58.5)),
        (-72.158, 3.57, None),  # 40
        (-403.126, 6.45, (1.54814, 45.8)),
        (-55.387, 3.12, None),
        (-240.425, 3.07, (1.883, 40.8)),
        (41.762, 7.82, (1.51742, 52.4)),
        (-80.743, 0.2, None),  # 45
        (104.922, 7.21, (1.497, 81.5)),
        (-28.804, 2.5, (1.83481, 42.7)),
        (-99.435, 1.18, None),
        (188.946, 5.33, (1.54814, 45.8)),
        (-47.537, 14.45, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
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

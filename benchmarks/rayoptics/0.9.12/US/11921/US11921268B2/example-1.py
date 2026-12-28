"""US11921268B2/example-1: zoom lens, 27 elements, 20.7 to 50.26 mm, f/2.25. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d17, d24, d27, d33
    1: (20.7, 2.25, 46.27, 1.0, 21.93, 5.26, 19.47),
    2: (30.69, 2.25, 35.19, 21.27, 8.56, 6.34, 11.48),
    3: (50.26, 2.25, 23.29, 41.54, 3.82, 1.31, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.73517e-06, -1.52063e-09, 7.6451e-13, -2.35615e-16, 3.23328e-20),
    9: (0.0, -1.76578e-06, 3.10072e-10, -6.02095e-14, 0.0, 0.0),
    29: (0.0, -2.41637e-06, 6.87661e-10, -2.69578e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d24, d27, d33):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (856.868, 2.8, (1.804, 46.5)),  # 1
        (39.683, 12.73, None),
        (105.94, 2.0, (1.76385, 48.5)),
        (50.554, 16.1, None),
        (-82.201, 1.7, (1.59522, 67.7)),  # 5
        (112.347, 4.31, None),
        (129.738, 8.02, (1.85478, 24.8)),
        (-266.748, 1.5, None),
        (99.577, 14.66, (1.53775, 74.7)),
        (-84.441, 4.01, None),  # 10
        (150.974, 2.0, (1.85478, 24.8)),
        (50.161, 13.39, (1.497, 81.5)),
        (-1126.158, 0.2, None),
        (116.163, 6.9, (1.43387, 95.1)),
        (-835.678, 1.24, None),  # 15
        (-23569.137, 9.55, (1.56384, 60.7)),
        (-73.041, d17, None),
        (841.013, 1.2, (1.76385, 48.5)),
        (33.77, 5.81, None),
        (-233.482, 1.0, (1.497, 81.5)),  # 20
        (34.072, 5.88, (1.95375, 32.3)),
        (702.154, 3.44, None),
        (-65.67, 1.1, (1.76385, 48.5)),
        (295.943, d24, None),
        (-85.169, 1.1, (1.883, 40.8)),  # 25
        (109.539, 3.03, (1.84666, 23.8)),
        (3278.217, d27, None),
        (0.0, 1.5, None),  # 28: stop
        (60.765, 8.3, (1.801, 35)),
        (-93.531, 0.2, None),  # 30
        (-198.551, 7.11, (1.6228, 57)),
        (-38.722, 1.3, (1.95375, 32.3)),
        (-103.069, d33, None),
        (39.409, 9.81, (1.48749, 70.2)),
        (-236.532, 0.2, None),  # 35
        (58.119, 1.3, (2.0509, 26.9)),
        (27.013, 7.4, (1.43875, 94.7)),
        (96.143, 3.0, None),
        (235.461, 3.6, (1.80518, 25.4)),
        (-139.053, 1.0, None),  # 40
        (136.841, 7.43, (1.8081, 22.8)),
        (-28.893, 1.0, (2.00069, 25.5)),
        (-105.194, 2.65, None),
        (-151.77, 1.0, (2.001, 29.1)),
        (26.618, 7.47, (1.497, 81.5)),  # 45
        (226.498, 1.93, None),
        (39.661, 5.44, (1.59551, 39.2)),
        (209.269, 47.78, None),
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

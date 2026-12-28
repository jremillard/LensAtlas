"""US8976271B2/example-7: zoom lens, 11 elements, 18.03 to 68.66 mm, f/2.88 to 5.94. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d21, d23
    1: (18.03, 2.88, 33.69, 1.1, 23.85, 0.77, 11.46, 6.32),
    2: (47.42, 4.57, 15.83, 14.03, 6.03, 2.42, 29.23, 5.03),
    3: (68.66, 5.94, 11.25, 20.22, 0.99, 16.5, 23.11, 6.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (7951.28, -8.46681e-06, 1.45376e-08, 0.0, 0.0),
    8: (0.372976, -1.13801e-05, -4.4967e-09, -4.98598e-10, 1.72434e-12),
    13: (-0.206246, -1.23394e-05, 1.79103e-07, -4.52541e-09, 2.60955e-11),
    14: (-58.6105, 8.28096e-06, 1.05159e-07, -2.3073e-09, 0.0),
    22: (1816.24, -1.28722e-05, 2.00678e-07, -8.68491e-10, 0.0),
    23: (1.08981, -2.12065e-05, 2.34886e-07, -9.22692e-10, 3.325e-13),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (219.691, 1.98, (1.84666, 23.9)),  # 1
        (77.011, 0.8, None),
        (110.857, 2.79, (1.7725, 49.6)),
        (-1566.128, 0.29, None),
        (57.811, 3.26, (1.7725, 49.6)),  # 5
        (516.857, d6, None),
        (1449.562, 1.45, (1.854, 40.4)),
        (17.597, 6.32, None),
        (-62.504, 1.16, (1.691, 54.8)),
        (79.992, 0.17, None),  # 10
        (27.282, 2.67, (1.94595, 18)),
        (61.859, d12, None),
        (15.625, 3.02, (1.85135, 40.1)),
        (127.225, 0.37, None),
        (13.245, 3.6, (1.7725, 49.6)),  # 15
        (2319.692, 0.7, (1.80518, 25.4)),
        (8.119, 1.97, None),
        (-1265.485, 1.74, (1.48749, 70.2)),
        (-42.123, 0.98, None),
        (0.0, d20, None),  # 20: stop
        (0.0, d21, None),
        (600.625, 5.12, (1.58313, 59.4)),
        (-35.796, d23, None),
        (0.0, 1.21, (1.51633, 64.1)),
        (0.0, 1.51, None),  # 25
        (0.0, 0.6, (1.51633, 64.1)),
        (0.0, 2.34, None),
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

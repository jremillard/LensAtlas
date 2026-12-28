"""US8456746B2/example-2: zoom lens, 28 elements, 4.45 to 57.85 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d21, d30, d33
    1: (4.45, 2.0, 51.02, 0.91, 42.27, 9.0),
    2: (57.85, 2.8, 5.43, 44.72, 6.22, 1.24),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-54.2173, -4.12872e-06, 1.90661e-06, -1.32181e-08, 3.73103e-11, 2.42261e-12, -1.91524e-13, 2.44378e-15, -6.77526e-19),
    11: (-2.28238, -6.36724e-07, -2.08837e-07, 5.61037e-10, 2.96604e-11, -1.11164e-11, 3.48782e-13, -3.18271e-16, -1.18721e-16),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (227.195, 2.5, (1.7725, 49.6)),
        (33.736, 19.76, None),
        (311.589, 1.85, (1.755, 52.3)),
        (80.391, 13.54, None),  # 5
        (-80.728, 1.75, (1.755, 52.3)),
        (-17642.01, 1.3, None),
        (135.169, 6.62, (1.80518, 25.4)),
        (-339.711, 1.16, None),
        (328.904, 9.4, (1.51633, 64.1)),  # 10
        (-74.094, 11.86, None),
        (1211.778, 8.57, (1.48749, 70.2)),
        (-67.682, 1.65, (1.883, 40.8)),
        (-126.215, 0.2, None),
        (182.391, 1.65, (2.0033, 28.3)),  # 15
        (55.727, 10.56, (1.497, 81.5)),
        (-405.898, 0.2, None),
        (130.732, 9.01, (1.497, 81.5)),
        (-91.216, 0.2, None),
        (57.687, 7.79, (1.62041, 60.3)),  # 20
        (1234.5, d21, None),
        (52.721, 0.75, (1.883, 40.8)),
        (13.435, 3.29, None),
        (67.192, 0.75, (1.883, 40.8)),
        (36.49, 2.83, None),  # 25
        (-48.656, 4.75, (1.80518, 25.4)),
        (-12.99, 0.8, (1.883, 40.8)),
        (-1003.16, 0.2, None),
        (33.652, 2.54, (1.68893, 31.1)),
        (1299.417, d30, None),  # 30
        (-26.243, 0.75, (1.755, 52.3)),
        (52.073, 2.45, (1.80809, 22.8)),
        (-173.421, d33, None),
        (0.0, 1.4, None),  # 34: stop
        (-1438.212, 3.38, (1.58913, 61.1)),  # 35
        (-65.0, 0.2, None),
        (-301.451, 3.38, (1.51742, 52.4)),
        (-58.843, 0.2, None),
        (217.057, 6.75, (1.51823, 58.9)),
        (-25.621, 1.2, (1.883, 40.8)),  # 40
        (-47.529, 32.5, None),
        (34.035, 6.83, (1.51742, 52.4)),
        (-82.561, 3.15, None),
        (6835.42, 1.2, (1.883, 40.8)),
        (22.127, 7.28, (1.51823, 58.9)),  # 45
        (-51.213, 0.24, None),
        (109.444, 5.31, (1.50127, 56.5)),
        (-25.177, 1.2, (1.90366, 31.3)),
        (-714.092, 5.16, None),
        (105.373, 3.62, (1.51633, 64.1)),  # 50
        (-57.1, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 5.0, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8675278B2/embodiment-3: zoom lens, 11 elements, 4.55 to 81.01 mm, f/3.6 to 6. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (4.55, 3.6, 43.8, 0.406, 16.172, 6.521, 3.343, 0.5922),
    2: (19.0, 5.0, 11.4, 15.463, 5.461, 9.821, 8.994, 0.595217),
    3: (81.01, 6.0, 2.9, 27.615, 0.9, 18.997, 2.675, 0.586988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.852e-05, -4.608e-06, 4.828e-08, 0.0),
    11: (0.0, -3.453e-04, -3.329e-05, 2.48e-06, -3.847e-08),
    12: (0.0, -2.434e-04, -3.781e-05, 3.12e-06, -5.9e-08),
    14: (-1.0, -3.328e-05, -6.212e-06, 4.129e-06, -3.858e-07),
    15: (0.0, 2.419e-04, 2.412e-05, -1.614e-06, 0.0),
    19: (0.0, -2.825e-04, 4.947e-05, -4.111e-06, 8.523e-08),
    20: (0.0, 2.756e-03, -1.762e-04, 1.763e-06, 6.352e-08),
    21: (0.0, 2.669e-03, -1.955e-04, 4.627e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.385, 0.9, (2.00069, 25.5)),  # 1
        (23.914, 0.193, None),
        (24.169, 3.449, (1.4586, 90.2)),
        (-5256.652, 0.1, None),
        (28.77, 2.315, (1.59282, 68.6)),  # 5
        (100.708, d6, None),
        (49.725, 0.7, (1.85135, 40.1)),
        (5.397, 2.544, None),
        (-33.259, 0.7, (1.72916, 54.7)),
        (9.886, 0.1, None),  # 10
        (7.759, 1.631, (2.00272, 19.3)),
        (19.234, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (5.603, 1.929, (1.497, 81.6)),
        (-13.345, 0.1, None),  # 15
        (5.649, 0.984, (1.5168, 64.2)),
        (6.76, 0.5, (2.00069, 25.5)),
        (4.108, d18, None),
        (13.643, 2.365, (1.54358, 55.7)),
        (-11.421, 0.1, None),  # 20
        (-13.735, 0.7, (1.60641, 27.2)),
        (-751.067, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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

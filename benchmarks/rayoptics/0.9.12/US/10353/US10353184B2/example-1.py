"""US10353184B2/example-1: zoom lens, 11 elements, 9.192 to 25.233 mm, f/1.48 to 2.94. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d9, d17, d19, d23
    1: (9.1916, 1.47847, 40.7594, 1.0347, 13.567, 10.4299, 1.28, 8.6539, 1.008, 1.384158),
    2: (15.2287, 2.90252, None, 9.2715, 7.6199, 4.8803, 1.06, 9.3733, 4.4304, 1.414977),
    3: (25.2331, 2.93969, None, 21.2145, 4.8916, 1.04, 1.06, 12.2839, 7.4822, 1.377098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.77033e-05, -7.35181e-07, 3.87064e-09, -8.52922e-12, 0.0),
    4: (-0.289966, 8.45198e-05, -6.27824e-07, 1.11137e-09, 1.09638e-12, 0.0),
    10: (0.0, -4.40239e-05, 1.5911e-07, -3.40443e-09, 7.92136e-12, 0.0),
    11: (0.0, 8.46482e-05, -5.88157e-08, -2.3739e-09, 1.05185e-11, 0.0),
    16: (0.0, 4.71339e-05, 2.53489e-07, 8.35339e-09, 0.0, 0.0),
    17: (0.0, 1.77648e-05, 1.02776e-06, 1.89649e-08, 0.0, 0.0),
    18: (0.920138, -1.02721e-04, -5.90975e-07, -1.21339e-08, 6.2319e-11, 3.109857e-12),
    19: (48.0, -6.65169e-05, -8.58466e-07, -3.71722e-09, 3.38607e-11, -9.91875e-21),
    20: (-11.4235, -1.78123e-03, 4.78222e-05, -6.1235e-07, 2.80767e-09, 4.44282e-22),
    21: (-3.31984, -1.86116e-03, 5.41771e-05, -7.00773e-07, 3.03657e-09, 3.54478e-22),
}  # fmt: skip


def rows(d2, d4, d8, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.8854, 3.2392, (1.72916, 54.7)),  # 1
        (-310.8473, d2, None),
        (-103.6061, 1.0, (1.805, 40.9)),
        (16.3301, d4, None),
        (-11.1166, 0.3, (1.5168, 64.2)),  # 5
        (157.6776, 0.005, (1.56732, 42.8)),
        (157.6776, 1.0994, (2.00272, 19.3)),
        (-40.9944, d8, None),
        (0.0, d9, None),  # 9: stop
        (14.7157, 5.5066, (1.55332, 71.5)),  # 10
        (-22.476, 1.1, None),
        (12.5524, 3.6735, (1.437, 95.1)),
        (-55.9008, 0.5423, None),
        (-241.9518, 0.3034, (1.80518, 25.5)),
        (10.763, 1.6995, None),  # 15
        (16.1545, 1.865, (1.58575, 59.5)),
        (65.593, d17, None),
        (16.8502, 3.017, (1.68893, 31.2)),
        (-604.7229, d19, None),
        (11.4458, 0.6295, (1.6355, 23.9)),  # 20
        (7.0709, 2.2459, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d23, None),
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

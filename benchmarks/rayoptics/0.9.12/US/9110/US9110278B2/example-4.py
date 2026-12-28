"""US9110278B2/example-4: zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d16, d31
    1: (11.3, 4.1, 62.42, 36.47, 4.48, 38.79478),
    2: (17.33, 4.1, 51.3, 13.23, 5.14, 50.976645),
    3: (23.3, 4.1, 42.88, 2.0, 5.79, 63.159566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.94782e-06, -6.13658e-09, 5.11232e-12, -2.37027e-15, 5.04845e-19, 0.0),
    4: (-0.365317, 9.64145e-06, -2.32268e-08, 4.17146e-11, -9.6637e-14, 6.07626e-17, 0.0),
    5: (1.03867, -2.01437e-06, -1.10269e-08, 2.20578e-11, -4.71505e-14, 3.34355e-17, -6.70766e-21),
    31: (-36.3296, 2.09015e-05, 3.75425e-08, 2.56281e-10, -2.15932e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d16, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (130.312, 3.5, (1.7725, 49.6)),  # 1
        (31.8, 9.06, None),
        (40.893, 3.5, (1.58313, 59.4)),
        (28.341, 6.81, None),
        (44.162, 2.8, (1.854, 40.4)),  # 5
        (22.356, 11.81, None),
        (-151.83, 2.0, (1.59522, 67.7)),
        (32.259, 5.59, None),
        (-269.657, 1.7, (1.59522, 67.7)),
        (56.161, 2.13, None),  # 10
        (47.567, 6.23, (1.834, 37.2)),
        (-103.398, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (22.995, 1.0, (1.91082, 35.3)),
        (13.351, 6.2, (1.6398, 34.5)),  # 15
        (180.927, d16, None),
        (67.633, 4.22, (1.54814, 45.8)),
        (-25.185, 0.17, None),
        (-28.675, 0.8, (1.91082, 35.3)),
        (60.274, 0.15, None),  # 20
        (25.254, 3.24, (1.59551, 39.2)),
        (167.8, 1.53, None),
        (0.0, 0.02, None),
        (40.878, 0.9, (1.83481, 42.7)),
        (12.912, 4.54, (1.497, 81.5)),  # 25
        (63.16, 0.15, None),
        (20.391, 6.57, (1.497, 81.5)),
        (-21.473, 0.15, None),
        (-42.995, 0.9, (1.7725, 49.6)),
        (14.919, 4.87, (1.58313, 59.4)),  # 30
        (-90.284, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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

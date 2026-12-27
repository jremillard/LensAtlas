"""US8446520B2/embodiment-3: zoom lens, 8 elements, 5.242 to 12.221 mm, f/2.07 to 2.86. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d14, d16, d18
    1: (5.242, 2.07092, 45.2836, 21.0288, 5.7474, 4.3088, 4.2712, 0.883415),
    2: (8.0004, 2.40703, None, 8.8031, 4.9089, 5.5978, 5.8264, 0.881216),
    3: (12.2208, 2.86353, None, 1.5, 2.9, 7.1913, 8.4646, 0.873095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.38335, 5.13474e-04, -3.40371e-06, 2.93983e-08, -7.99911e-11, 0.0),
    3: (0.0, -3.1044e-07, 5.90876e-09, 0.0, 0.0, 0.0),
    5: (-0.511546, -3.37256e-06, -2.47048e-06, 1.54019e-07, -4.29662e-09, 0.0),
    10: (0.183293, -2.87629e-04, 5.82833e-06, -6.20443e-07, 1.88935e-08, 0.0),
    16: (0.0, 5.68928e-05, 1.42306e-05, -1.7217e-06, 8.29689e-08, -1.47e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.475, 1.85, (1.68966, 53)),  # 1
        (7.496, 4.875, None),
        (13.062, 1.55, (1.99537, 20.7)),
        (16.139, d4, None),
        (10.441, 1.811, (1.8047, 41)),  # 5
        (-28.713, 0.3, None),
        (-30.994, 0.7, (1.8061, 33.3)),
        (12.274, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (10.047, 2.6, (1.68863, 52.8)),  # 10
        (-55.914, 0.3, None),
        (14.286, 1.53, (1.883, 40.8)),
        (-14.493, 0.4, (1.72825, 28.3)),
        (6.37, d14, None),
        (14.84, 1.527, (1.51443, 63.3)),  # 15
        (-66.892, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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

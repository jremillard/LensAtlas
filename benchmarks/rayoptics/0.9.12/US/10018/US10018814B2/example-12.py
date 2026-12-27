"""US10018814B2/example-12: zoom lens, 16 elements, 16.48 to 58.22 mm, f/2.88 to 4.49. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28
    1: (16.48, 2.88, 40.8, 1.0, 18.296, 3.0, 2.354, 3.12),
    2: (34.23, 3.99, None, 10.016, 5.24, 6.945, 18.768, 2.848),
    3: (58.22, 4.49, None, 25.0, 0.8, 6.827, 30.128, 1.986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.2955e-05, 2.50726e-07, -1.33649e-09, -9.20595e-12),
    7: (0.0, -6.40436e-05, 3.01735e-07, -2.60073e-09, 0.0),
    10: (0.0, -1.8519e-05, -4.30274e-09, -2.1414e-10, 6.29617e-13),
    16: (0.0, 1.21548e-05, -3.28136e-08, 1.45941e-09, -1.15076e-11),
    21: (0.0, -2.85327e-05, 8.17418e-08, 1.11021e-09, 0.0),
    24: (0.0, -3.56325e-05, 1.57588e-07, 3.97044e-10, 5.59729e-12),
    25: (0.0, -4.55529e-05, 4.82262e-08, 1.53635e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.40832, 1.5, (1.94594, 18)),  # 1
        (34.66455, 6.713, (1.804, 46.6)),
        (127.07483, d3, None),
        (55.81938, 1.0, (1.804, 46.6)),
        (11.58349, 9.722, None),  # 5
        (-46.8655, 1.0, (1.72903, 54)),
        (51.87909, 0.783, None),
        (59.79626, 2.014, (1.94594, 18)),
        (-2186.0728, d9, None),
        (27.26861, 3.2, (1.72903, 54)),  # 10
        (-129.16671, 1.8, None),
        (0.0, 1.5, None),  # 12: stop
        (68.38177, 2.869, (1.48749, 70.3)),
        (202.75413, 1.0, (1.78472, 25.6)),
        (39.83391, 1.2, None),  # 15
        (142.37742, 0.85, (1.72903, 54)),
        (16.28016, 4.757, (1.49782, 82.6)),
        (-23.81991, d18, None),
        (34.83439, 2.38, (1.49782, 82.6)),
        (-181.29602, d20, None),  # 20
        (318.18531, 2.0, (1.6935, 53.2)),
        (79.44709, 2.209, None),
        (-45.33154, 1.0, (1.77377, 47.2)),
        (-60.05145, 7.053, None),
        (-1295.5484, 5.0, (1.59255, 67.9)),  # 25
        (-26.79305, 1.384, None),
        (-28.73919, 4.2, (1.59319, 67.9)),
        (-20.59136, d28, None),
        (-30.60749, 0.85, (1.80809, 22.7)),
        (-206.61166, 12.997, None),  # 30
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

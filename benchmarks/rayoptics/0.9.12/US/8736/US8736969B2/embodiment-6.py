"""US8736969B2/embodiment-6: zoom lens, 28 elements, 4.7 to 42.3 mm, f/1.9 to 2.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 35

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32, d34
    1: (4.7, 1.9, 49.48, 0.46, 43.59, 10.51, 0.42),
    2: (42.3, 2.06, 7.41, 40.76, 3.71, 0.31, 10.2),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (6.5224, -3.40264e-06, 4.2761e-07, 4.23765e-09, -1.49719e-11, -2.56601e-12, 9.45187e-16, 2.51021e-16, -1.64736e-18),
    10: (-1.65695, 4.33724e-07, -1.39543e-07, 2.25435e-08, -4.32716e-10, -1.47654e-11, 8.0063e-13, -1.25067e-14, 4.53467e-17),
}  # fmt: skip


def rows(d20, d29, d32, d34):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (165.849, 2.5, (1.7725, 49.6)),  # 1
        (36.36, 18.13, None),
        (183.661, 1.85, (1.755, 52.3)),
        (64.874, 14.47, None),
        (-90.184, 1.75, (1.816, 46.6)),  # 5
        (1756.478, 0.2, None),
        (120.118, 5.46, (1.76182, 26.5)),
        (787.587, 2.35, None),
        (2156.112, 8.09, (1.62041, 60.3)),
        (-81.796, 5.04, None),  # 10
        (295.901, 9.76, (1.497, 81.5)),
        (-92.284, 1.65, (1.801, 35)),
        (-121.041, 0.2, None),
        (96.813, 1.65, (2.0033, 28.3)),
        (49.087, 13.84, (1.497, 81.5)),  # 15
        (-712.253, 0.2, None),
        (137.308, 8.08, (1.48749, 70.2)),
        (-189.895, 0.2, None),
        (93.63, 8.96, (1.62041, 60.3)),
        (-165.878, d20, None),  # 20
        (36.239, 0.75, (1.883, 40.8)),
        (24.388, 2.73, None),
        (147.885, 0.75, (1.883, 40.8)),
        (16.833, 4.88, None),
        (-64.198, 5.64, (1.76182, 26.5)),  # 25
        (-13.083, 0.8, (1.883, 40.8)),
        (-602.692, 0.2, None),
        (34.611, 2.34, (1.78472, 25.7)),
        (191.329, d29, None),
        (-27.266, 0.75, (1.7725, 49.6)),  # 30
        (51.141, 1.9, (1.80809, 22.8)),
        (-165.052, d32, None),
        (314.871, 2.03, (1.58913, 61.1)),
        (-189.004, d34, None),
        (0.0, 1.0, None),  # 35: stop
        (102.929, 3.95, (1.6485, 53)),
        (-78.141, 0.2, None),
        (61.204, 6.46, (1.51742, 52.4)),
        (-30.501, 1.2, (1.83481, 42.7)),
        (-164.664, 32.0, None),  # 40
        (99.273, 5.08, (1.6485, 53)),
        (-40.633, 4.6, None),
        (-38.211, 1.2, (1.883, 40.8)),
        (23.622, 6.34, (1.51633, 64.1)),
        (-53.232, 0.19, None),  # 45
        (36.618, 8.04, (1.48749, 70.2)),
        (-23.147, 1.2, (1.883, 40.8)),
        (-125.102, 0.2, None),
        (120.257, 5.75, (1.62041, 60.3)),
        (-34.145, 4.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 8.17, None),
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

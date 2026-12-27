"""US9052496B2/example-1: zoom lens, 12 elements, 12.249 to 58.644 mm, f/3.9 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21
    1: (12.249, 3.9, 42.5, 0.5, 4.365, 3.766, 1.2, 3.906),
    2: (25.475, 5.5, None, 9.296, 3.509, 1.0, 2.437, 16.11),
    3: (58.644, 6.1, None, 25.013, 1.0, 1.0, 4.047, 24.177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -8.937e-04, 4.4139e-05, -1.6958e-06, 3.3206e-08),
    9: (0.0, -8.6521e-04, 4.723e-05, -1.879e-06, 3.9393e-08),
    13: (0.0, -2.2e-05, -8.4302e-07, -1.4e-08, 3.6867e-10),
    14: (0.0, -6.1483e-05, -2.8928e-06, -4.6937e-08, 1.1518e-09),
    18: (0.0, -7.1544e-05, -5.0995e-06, -7.6392e-08, -2.8439e-09),
    19: (0.0, 4.6268e-04, 1.919e-06, -8.307e-08, -2.6743e-11),
    20: (0.0, 4.1877e-04, -7.3611e-06, -3.2351e-07, 7.1729e-09),
    21: (0.0, 4.6187e-04, -9.6978e-06, -2.4869e-07, 6.425e-09),
    22: (0.0, 2.1271e-05, -1.1901e-07, 4.1202e-09, -2.992e-11),
    23: (0.0, 4.9454e-05, -3.7779e-07, 6.817e-09, -3.5156e-11),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.695, 1.4, (1.84666, 23.78)),  # 1
        (34.063, 4.9, (1.618, 63.33)),
        (165.037, 0.1, None),
        (41.121, 3.3, (1.603, 65.44)),
        (102.492, d5, None),  # 5
        (36.874, 1.2, (1.883, 40.76)),
        (7.454, 4.653, None),
        (-12.567, 1.0, (1.72903, 54.04)),
        (32.827, 0.1, None),
        (41.935, 1.9, (1.94595, 17.98)),  # 10
        (-39.659, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.367, 2.936, (1.59201, 67.02)),
        (71.488, 0.1, None),
        (12.079, 5.248, (1.497, 81.54)),  # 15
        (-8.796, 0.7, (1.90366, 31.32)),
        (-177.565, 0.1, None),
        (24.703, 1.6, (1.6935, 53.18)),
        (-66.287, d19, None),
        (-34.654, 0.8, (1.53071, 55.69)),  # 20
        (33.314, d21, None),
        (-67.05, 4.46, (1.53071, 55.69)),
        (-17.496, 13.847, None),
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

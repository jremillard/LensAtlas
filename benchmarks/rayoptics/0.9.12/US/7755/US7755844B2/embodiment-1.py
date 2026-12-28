"""US7755844B2/embodiment-1: zoom lens, 16 elements, 10.51 to 107.09 mm, f/2.79 to 5.88. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d36
    1: (10.51, 2.79, 40.37, 1.3, 18.9706, 5.7919, 2.5, 0.51017),
    2: (26.5, 4.05, 17.285, 11.7055, 8.8428, 3.2773, 18.6717, 0.528332),
    3: (70.0, 5.65, 6.71, 27.4463, 3.6767, 1.8908, 34.1956, 0.554348),
    4: (107.09, 5.88, 4.42, 32.7112, 1.3, 1.2, 40.2742, 0.567345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.4334, -5.5195e-05, -5.9679e-07, 2.1628e-09, -8.473e-11),
    21: (-1.4185, -1.5577e-04, -1.0156e-06, 2.6592e-09, -9.3276e-11),
    23: (2.6126, 1.6577e-04, 5.6884e-07, -5.2215e-10, 4.9556e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.1977, 1.2, (1.84666, 23.78)),  # 1
        (38.7538, 4.53, (1.497, 81.54)),
        (-796.132, 0.5, None),
        (50.782, 3.0, (1.6485, 53.03)),
        (248.3879, d5, None),  # 5
        (400.0, 1.0, (1.80139, 45.45)),
        (12.0931, 3.39, None),
        (-38.3755, 0.85, (1.7725, 49.6)),
        (20.507, 0.16, None),
        (20.4766, 3.14, (1.8081, 22.76)),  # 10
        (-31.7038, 0.45, None),
        (-23.2526, 0.85, (1.755, 52.32)),
        (809.1098, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (17.9565, 2.41, (1.618, 63.33)),  # 15
        (-32.0861, 0.1, None),
        (26.8959, 2.47, (1.497, 81.54)),
        (-16.6775, 0.8, (1.883, 40.76)),
        (85.1968, 1.75, None),
        (-9.4552, 0.94, (1.80139, 45.45)),  # 20
        (-12.6387, d21, None),
        (29.4653, 2.63, (1.618, 63.33)),
        (-18.1939, 0.5, None),
        (18.5749, 3.06, (1.603, 65.44)),
        (-18.3613, 1.09, (1.7725, 49.6)),  # 25
        (13.2806, d26, None),
        (29.6484, 2.8, (1.497, 81.54)),
        (-199.5333, 1.73, None),
        (-47.4582, 0.85, (1.713, 53.86)),
        (-136.3316, 7.83, None),  # 30
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 35
        (0.0, d36, None),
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

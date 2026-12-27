"""US8542446B2/embodiment-5: zoom lens, 12 elements, 4.65 to 64.999 mm, f/3.58 to 6.28. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.65, 3.58003, 40.7265, 0.305, 19.0154, 5.3359, 3.0445, 0.904619),
    2: (17.4002, 5.47052, None, 13.1596, 5.8493, 5.8777, 9.5789, 0.890414),
    3: (64.9995, 6.27507, None, 25.0706, 1.3032, 14.8307, 4.2257, 0.840267),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -7.18404e-04, -2.38605e-05, -8.2273e-07, 0.0),
    20: (0.0, -1.44429e-04, 3.93254e-06, 3.07661e-07, -1.38658e-08),
    21: (0.0, -1.01717e-04, 2.1363e-06, 4.46802e-07, -1.80129e-08),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.8276, 0.75, (1.84666, 23.8)),  # 1
        (28.213, 0.01, (1.56732, 42.8)),
        (28.213, 3.277, (1.497, 81.6)),
        (-1107.8748, 0.15, None),
        (25.2966, 2.383, (1.72916, 54.7)),  # 5
        (77.8517, d6, None),
        (64.5421, 0.3, (1.883, 40.8)),
        (5.7281, 2.9078, None),
        (-28.8918, 0.3, (1.7859, 43.9)),
        (16.4955, 0.4155, None),  # 10
        (11.4171, 1.415, (1.94595, 18)),
        (54.3402, d12, None),
        (6.0373, 3.3296, (1.497, 81.6)),
        (-48.6335, 0.9326, None),
        (12.1769, 3.2418, (1.8047, 41)),  # 15
        (-40.5576, 0.01, (1.56732, 42.8)),
        (-40.5576, 0.4, (1.84666, 23.8)),
        (7.3379, 0.3, None),
        (0.0, d19, None),  # 19: stop
        (10.7096, 1.7945, (1.525, 70.3)),  # 20
        (682.8765, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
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

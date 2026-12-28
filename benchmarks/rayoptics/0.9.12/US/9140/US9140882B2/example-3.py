"""US9140882B2/example-3: zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.1. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d27, d31
    1: (4.04999, 2.91874, None, 0.9, 35.76116, 5.95353, 4.83329, 0.530285),
    2: (10.79998, 3.71182, 20.77613, 15.68436, 15.85696, 6.96392, 11.32668, 0.530462),
    3: (27.00005, 4.50821, 8.53607, 33.48573, 7.7692, 5.4993, 19.98772, 0.530656),
    4: (68.80017, 5.00673, 3.38091, 49.0259, 3.30159, 5.4993, 24.48778, 0.530721),
    5: (176.29984, 6.10493, 1.29844, 57.66331, 1.85, 31.48557, 3.00152, 0.530657),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.0219, -1.13492e-04, -1.50547e-06, 0.0),
    17: (0.0, 1.30617e-06, 6.66535e-07, 0.0),
    21: (-1.7035, -1.60639e-05, 9.72826e-06, 2.94596e-08),
    22: (2.9454, 7.38192e-05, 1.10077e-05, 0.0),
}  # fmt: skip


def rows(d7, d14, d24, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (227.6993, 1.8, (1.910822, 35.25)),  # 1
        (67.7805, 5.5, (1.49782, 82.57)),
        (-462.0134, 0.2, None),
        (79.2518, 3.1, (1.59319, 67.9)),
        (469.5092, 0.1, None),  # 5
        (45.4477, 3.4, (1.49782, 82.57)),
        (163.8389, d7, None),
        (128.1731, 1.1, (1.883, 40.66)),
        (7.8146, 4.62, None),
        (-26.5827, 0.9, (1.7725, 49.62)),  # 10
        (31.5337, 0.2, None),
        (16.3913, 4.4, (1.80518, 25.45)),
        (-13.3349, 1.0, (1.883, 40.66)),
        (255.5415, d14, None),
        (0.0, 0.75, None),  # 15: stop
        (8.1123, 2.5, (1.592014, 67.02)),
        (-479.6573, 0.2, None),
        (12.1924, 2.4, (1.49782, 82.57)),
        (-97.0365, 0.9, (1.834, 37.18)),
        (6.8185, 1.8, None),  # 20
        (11.3879, 1.9, (1.6935, 53.2)),
        (-17.3247, 0.8, None),
        (-25.9239, 0.8, (1.83481, 42.73)),
        (29.4116, d24, None),
        (17.1867, 2.0, (1.48749, 70.32)),  # 25
        (-39.1837, 0.8, (1.801, 34.92)),
        (-186.1871, d27, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.39, None),
        (0.0, 0.5, (1.5168, 63.88)),  # 30
        (0.0, d31, None),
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

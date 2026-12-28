"""US8203799B2/example-13: zoom lens, 15 elements, 6.679 to 24.526 mm, f/4.62 to 4.9. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d15, d18, d24, d29
    1: (6.67868, 4.6193, 33.1, 0.4, 9.0918, 3.61041, 2.79065, 1.47909),
    2: (11.38471, 4.5976, 18.6, 4.63465, 4.85627, 3.82028, 3.01259, 1.04961),
    3: (24.52645, 4.9, 8.5, 8.89213, 0.6, 4.3829, 1.10489, 2.39125),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.3519e-04, 4.5369e-05, -1.1271e-06, 1.0066e-08),
    2: (0.0, -5.1729e-04, 4.3348e-05, -8.7937e-07, 5.9247e-09),
    5: (0.0, -2.4764e-04, -1.0102e-06, 8.9665e-08, -1.3013e-09),
    6: (0.0, -9.5583e-05, 0.0, 0.0, 0.0),
    7: (0.0, 9.9246e-06, -1.0102e-06, 5.948e-08, -8.4368e-10),
    10: (0.0, 6.0691e-04, -1.6979e-04, 1.7728e-05, -1.2188e-06),
    12: (0.0, 1.7628e-04, 1.4362e-05, 0.0, 0.0),
    13: (0.0, 2.5566e-05, -5.5581e-05, 0.0, 0.0),
    16: (0.0, -6.131e-04, -4.466e-07, -7.2922e-07, 0.0),
    24: (0.0, 3.9746e-04, 1.2542e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d18, d24, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-21.5367, 1.0, (2.0017, 20.6)),  # 1
        (33.0691, 0.8, None),
        (0.0, 9.0, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (12.4749, 0.15, (1.63387, 23.38)),  # 5
        (12.2905, 3.6, (1.7432, 49.34)),
        (-16.0856, d7, None),
        (12.7047, 0.5, (1.883, 40.76)),
        (4.3608, 1.7, None),
        (-8.0909, 0.6, (1.53071, 55.69)),  # 10
        (-77.7299, 0.4, (1.763, 15.8)),
        (-21.7681, 0.6, (1.53071, 55.69)),
        (-116.0235, 0.15, None),
        (10.053, 1.0, (1.84666, 23.78)),
        (18.0309, d15, None),  # 15
        (6.7436, 1.6, (1.58313, 59.38)),
        (-19.6603, 0.7, None),
        (0.0, d18, None),  # 18: stop
        (-671.5816, 0.5, (1.92286, 20.88)),
        (6.5978, 0.4, None),  # 20
        (94.584, 1.2, (1.58313, 59.38)),
        (-12.4231, 0.15, None),
        (6.2671, 1.5, (1.58313, 59.38)),
        (-13.3108, d24, None),
        (-8.354, 0.6, (1.883, 40.76)),  # 25
        (8.4163, 0.8, None),
        (-56.8055, 0.6, (1.7725, 49.6)),
        (15.0, 2.2, (1.51742, 52.43)),
        (-6.7729, d29, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 30
        (0.0, 0.39778, None),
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

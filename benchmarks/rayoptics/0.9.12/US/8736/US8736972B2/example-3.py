"""US8736972B2/example-3: zoom lens, 11 elements, 2.96 to 6.96 mm, f/3.66 to 5.05. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d18
    1: (2.96, 3.66, 55.89, 11.63417, 8.47522, 3.0),
    2: (4.91, 4.27, None, 3.98852, 7.95169, 11.16918),
    3: (6.96, 5.05, None, 1.0, 3.6, 18.5094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.32997e-04, 9.81077e-06, -3.4961e-07, 3.32818e-09),
    2: (0.0, -5.57781e-04, -2.2122e-05, 2.23257e-06, -1.03032e-07),
    7: (0.0, -2.2912e-05, -7.02462e-06, 7.27296e-07, -2.4126e-08),
    9: (0.0, -5.42698e-05, 2.84884e-05, -3.99752e-06, 3.52551e-07),
    10: (0.0, 3.33188e-04, 4.47444e-05, -5.9745e-06, 4.98472e-07),
    19: (0.0, -2.9619e-04, -2.19516e-05, 3.85472e-07, -2.49988e-08),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4216.1852, 0.6, (1.8513, 40.1)),  # 1
        (5.3683, 2.6413, None),
        (0.0, 7.7, (1.804, 46.57)),
        (0.0, 1.2, None),
        (-7.0995, 0.5351, (1.883, 40.8)),  # 5
        (18.5486, 1.8998, (1.8048, 24.73)),
        (-9.4688, d7, None),
        (0.0, 0.1, None),  # 8: stop
        (7.0238, 2.9989, (1.5891, 61.25)),
        (-21.8747, 1.0, None),  # 10
        (8.893, 1.3893, (1.4969, 81.6)),
        (-8.206, 0.5, (1.834, 37.34)),
        (7.9729, 0.6128, None),
        (-12.6989, 0.7262, (1.7199, 50.34)),
        (-9.5168, d15, None),  # 15
        (15.1315, 2.3811, (1.4969, 81.6)),
        (-11.0, 0.5, (1.6989, 30.05)),
        (-20.7664, d18, None),
        (8.4, 3.0, (1.4874, 70.44)),
        (-9.2, 1.0, (1.9036, 31.31)),  # 20
        (-18.6066, 0.5, None),
        (0.0, 0.2, (1.5167, 64.19)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5167, 64.19)),
        (0.0, 0.4, None),  # 25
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

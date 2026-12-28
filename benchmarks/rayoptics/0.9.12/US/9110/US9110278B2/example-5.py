"""US9110278B2/example-5: zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1. RayOptics 0.9.12.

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
    1: (11.3, 4.1, 62.42, 38.24, 4.45, 38.818094),
    2: (18.0, 4.1, 50.24, 12.09, 4.92, 52.458087),
    3: (23.3, 4.1, 42.88, 2.0, 5.49, 63.325145),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.13417e-05, -1.81623e-08, 9.88199e-12, 2.9456e-15, -4.09193e-18, 0.0),
    4: (-1.20063, -1.8406e-05, 6.29694e-08, 2.25242e-12, -1.81953e-13, 1.4086e-16, 0.0),
    6: (-0.875669, 1.49897e-05, -5.16486e-08, 3.27081e-10, -8.48991e-13, 1.14217e-15, -7.2533e-20),
    31: (11.6406, 2.90717e-05, 8.11969e-08, -2.52083e-10, 3.27569e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d16, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.312, 3.5, (1.7725, 49.6)),  # 1
        (38.244, 4.47, None),
        (38.87, 3.5, (1.58313, 59.4)),
        (15.593, 16.34, None),
        (99.417, 2.8, (1.854, 40.4)),  # 5
        (42.615, 7.83, None),
        (-776.355, 2.0, (1.59522, 67.7)),
        (28.871, 7.16, None),
        (-87.686, 1.7, (1.59522, 67.7)),
        (42.873, 1.96, None),  # 10
        (44.127, 7.02, (1.883, 40.8)),
        (-95.316, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (23.763, 1.0, (1.91082, 35.3)),
        (13.492, 5.71, (1.6398, 34.5)),  # 15
        (217.234, d16, None),
        (74.209, 4.53, (1.54814, 45.8)),
        (-24.27, 0.15, None),
        (-26.867, 0.9, (1.91082, 35.3)),
        (87.166, 0.15, None),  # 20
        (26.548, 4.05, (1.59551, 39.2)),
        (-169.73, 1.5, None),
        (0.0, 0.0, None),
        (62.658, 0.9, (1.83481, 42.7)),
        (12.87, 4.64, (1.497, 81.5)),  # 25
        (53.585, 0.15, None),
        (21.447, 6.3, (1.497, 81.5)),
        (-20.357, 0.15, None),
        (-32.621, 0.9, (1.7725, 49.6)),
        (14.904, 6.72, (1.58313, 59.4)),  # 30
        (-45.303, d31, None),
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

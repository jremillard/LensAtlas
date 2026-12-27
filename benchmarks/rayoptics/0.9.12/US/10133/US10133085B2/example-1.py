"""US10133085B2/example-1: zoom lens, 17 elements, 12.283 to 98.501 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d30
    1: (12.283, 4.08, 41.6, 0.6, 42.474, 1.984, 2.963, 16.324373),
    2: (34.65, 4.08, None, 15.147, 9.145, 14.012, 9.511, 16.325914),
    3: (98.501, 4.078, None, 69.59, 1.094, 19.446, 20.57, 16.331057),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.7729e-06, 8.2311e-08, -4.01e-10, 6.4707e-13),
    7: (0.0, -9.0338e-06, 4.851e-08, 4.9964e-10, -4.67e-12),
    14: (0.0, 5.8905e-06, 1.3995e-08, -1.551e-11, 0.0),
    15: (0.0, 3.944e-05, 2.4403e-08, -6.7933e-11, 0.0),
    21: (0.0, -2.0409e-06, 7.5819e-10, 2.9761e-11, 0.0),
    26: (0.0, -1.8749e-06, 6.5424e-09, -7.2311e-12, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.91, 2.25, (1.85478, 24.8)),  # 1
        (84.831, 6.888, (1.497, 81.54)),
        (1062.746, 0.15, None),
        (81.135, 4.788, (1.497, 81.54)),
        (191.519, d5, None),  # 5
        (459.062, 1.5, (1.88202, 37.22)),
        (17.961, 7.677, None),
        (-29.044, 1.0, (1.70154, 41.24)),
        (26.622, 6.689, (2.00069, 25.46)),
        (-36.383, 1.886, None),  # 10
        (-21.481, 1.0, (1.883, 40.76)),
        (-55.189, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (26.975, 3.79, (1.58313, 59.38)),
        (-2309.789, 5.234, None),  # 15
        (-424.469, 3.909, (1.497, 81.54)),
        (-27.528, 0.2, None),
        (57.112, 1.0, (1.74077, 27.79)),
        (18.222, 7.206, (1.497, 81.54)),
        (-41.721, d20, None),  # 20
        (189.338, 0.9, (1.8061, 40.92)),
        (13.844, 2.196, (1.8081, 22.76)),
        (22.154, d23, None),
        (52.938, 4.732, (1.497, 81.54)),
        (-37.941, 2.395, None),  # 25
        (338.438, 0.9, (1.8061, 40.92)),
        (20.646, 1.96, (1.8081, 22.76)),
        (24.756, 1.595, None),
        (27.418, 5.491, (1.48749, 70.23)),
        (-65.872, d30, None),  # 30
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

"""US8786956B2/example-2: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.63. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 23.261, 1.672, 3.216, 1.999321),
    2: (12.728, 3.966, None, 10.827, 3.333, 5.845, 1.997568),
    3: (17.55, 4.627, None, 2.214, 5.147, 10.151, 1.9986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.0214e-04, -6.00174e-07, 2.2442e-09, -4.809e-12, 5.20313e-15, -1.79087e-18),
    2: (0.0, 9.78982e-05, -2.21671e-07, -5.66777e-09, 5.44982e-11, -2.12181e-13, 2.91501e-16),
    16: (0.0, 1.61619e-04, -1.25844e-06, 6.42395e-08, -2.13844e-09, 1.94869e-11, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (168.554, 2.6, (1.8086, 40.41)),  # 1
        (22.517, 6.957, None),
        (-60.873, 1.2, (1.6968, 55.48)),
        (15.232, 8.232, None),
        (35.536, 2.139, (1.90366, 31.31)),  # 5
        (141.629, d6, None),
        (13.966, 2.224, (1.51823, 58.96)),
        (-128.31, 1.5, None),
        (0.0, 7.567, None),  # 9: stop
        (-11.663, 1.887, (1.834, 37.35)),  # 10
        (-32.179, 0.3, None),
        (12.092, 0.7, (1.7725, 49.65)),
        (7.757, 4.518, (1.497, 81.61)),
        (-17.599, 0.3, None),
        (28.878, 1.5, (1.58313, 59.38)),  # 15
        (-456.367, d16, None),
        (328.981, 0.8, (1.91082, 35.25)),
        (16.445, d18, None),
        (32.73, 3.427, (1.48749, 70.45)),
        (-60.808, 11.0, None),  # 20
        (0.0, 3.0, (1.5168, 64.2)),
        (0.0, d22, None),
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

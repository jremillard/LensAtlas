"""US10295805B2/table-17: zoom lens, 17 elements, 11.29 to 18.76 mm, f/2.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d17, d21, d29
    1: (11.29, 2.8, 52.6, 14.777, 3.874, 7.097, 36.717531),
    2: (14.01, 2.8, 45.3, 8.274, 7.69, 4.599, 40.768658),
    3: (18.76, 2.8, 36.6, 1.617, 11.932, 0.989, 49.295815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 7.372e-06, -6.609e-08, 2.142e-10, -1.228e-12, 1.55e-15),
    23: (0.0, 3.151e-05, -1.891e-07, -1.541e-10, 4.609e-12, 0.0),
    24: (0.0, 3.123e-06, -1.923e-07, -7.272e-11, 3.649e-12, 2.509e-15),
}  # fmt: skip


def rows(d12, d17, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.468, 1.91, (1.65, 60.2)),  # 1
        (25.315, 0.18, None),
        (24.421, 3.0, (1.52538, 56.3)),
        (13.087, 5.996, None),
        (23.492, 1.7, (1.82, 46)),  # 5
        (14.448, 8.806, None),
        (-33.696, 1.0, (1.81, 46.5)),
        (17.284, 5.151, (1.54, 46)),
        (173.777, 0.5, None),
        (32.066, 8.236, (1.54, 48.6)),  # 10
        (-18.978, 1.2, (1.804, 46.6)),
        (-36.81, d12, None),
        (34.521, 2.701, (1.85, 26.5)),
        (18.344, 4.86, (1.6, 38.4)),
        (-71.966, 4.8, None),  # 15
        (78.577, 2.58, (1.60342, 38)),
        (-128.192, d17, None),
        (0.0, 2.895, None),  # 18: stop
        (-33.829, 1.22, (1.8, 47.3)),
        (20.819, 3.122, (1.85, 23.6)),  # 20
        (117.441, d21, None),
        (24.711, 6.46, (1.497, 81.6)),
        (-27.418, 0.25, None),
        (-115.024, 0.2, (1.52972, 42.7)),
        (-93.537, 1.2, (1.9165, 31.6)),  # 25
        (20.038, 6.754, (1.497, 81.6)),
        (-63.727, 0.15, None),
        (62.748, 5.981, (1.497, 81.6)),
        (-37.225, d29, None),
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

"""US7173770B2/data-2: zoom lens, 6 elements, 28.94 to 115.8 mm, f/6 to 13.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11, d13
    1: (28.94, 6.0, 37.5, 1.82, 2.65, 12.76, 8.446846),
    2: (57.95, 9.2, 20.3, 5.41, 3.44, 7.36, 30.549744),
    3: (115.8, 13.4, 10.5, 12.77, 4.22, 3.68, 65.235407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -2.2952e-05, 4.9641e-07, 3.3577e-08, 9.34e-11),
    11: (0.0, 8.96e-05, 1.7434e-06, -2.0088e-08, 9.1843e-10),
    12: (0.0, 7.8974e-05, 3.6755e-07, -2.2277e-09, 1.9965e-11),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.426, 1.0, (1.6727, 32.1)),  # 1
        (-36.743, 0.2, None),
        (24.426, 2.46, (1.48749, 70.23)),
        (-30.5, d4, None),
        (0.0, d5, None),  # 5: stop
        (-10.486, 1.0, (1.741, 52.64)),
        (-104.115, 0.2, None),
        (42.619, 3.0, (1.51742, 52.43)),
        (-17.557, 0.2, None),
        (127.054, 3.35, (1.58313, 59.46)),  # 10
        (-12.398, d11, None),
        (-13.042, 1.5, (1.7432, 49.34)),
        (177.614, d13, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US7173770B2/data-1: zoom lens, 6 elements, 28.94 to 115.8 mm, f/5.9 to 13.4. RayOptics 0.9.12.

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
    1: (28.94, 5.9, 37.45, 2.34, 2.55, 12.54, 8.289877),
    2: (58.0, 9.1, 20.4, 5.86, 3.66, 7.08, 30.174685),
    3: (115.8, 13.4, 10.55, 12.29, 4.77, 3.45, 65.680753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 9.5186e-05, 5.5869e-07, -6.9259e-09, 1.2356e-10),
    12: (0.0, 1.0076e-04, 1.7893e-07, -7.6886e-10, 2.3066e-11),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19.081, 1.0, (1.6727, 32.1)),  # 1
        (-38.04, 0.2, None),
        (23.222, 2.46, (1.48749, 70.23)),
        (-34.496, d4, None),
        (0.0, d5, None),  # 5: stop
        (-10.58, 1.0, (1.72916, 54.68)),
        (-72.938, 0.23, None),
        (73.863, 2.81, (1.51823, 58.9)),
        (-15.671, 0.2, None),
        (116.92, 3.3, (1.58313, 59.46)),  # 10
        (-13.127, d11, None),
        (-12.183, 1.5, (1.6935, 53.18)),
        (175.199, d13, None),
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

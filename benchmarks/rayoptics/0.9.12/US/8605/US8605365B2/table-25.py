"""US8605365B2/table-25: zoom lens, 8 elements, 2.69 to 9 mm, f/1.34 to 2.74. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.69, 1.34, 65.6, 10.837, 10.618, 5.700692),
    2: (9.0, 2.74, 19.0, 1.433, 0.8, 15.518529),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.312e-04, -1.24e-06, -2.45e-08),
    12: (0.0, 2.924e-04, -2.15e-06, 2.17e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.064, 1.0, (1.834, 37.2)),  # 1
        (9.763, 3.89, None),
        (16.614, 0.9, (1.72916, 54.7)),
        (6.818, 4.82, None),
        (-16.256, 0.8, (1.497, 81.6)),  # 5
        (10.447, 2.73, (1.80518, 25.4)),
        (78.0, d7, None),
        (0.0, d8, None),  # 8: stop
        (8.873, 2.0, (1.48749, 70.2)),
        (12.947, 0.1, None),  # 10
        (8.788, 4.62, (1.58913, 61.2)),
        (-34.459, 0.1, None),
        (23.44, 0.89, (1.80518, 25.4)),
        (5.285, 4.75, (1.51742, 52.4)),
        (-18.414, 1.0, None),  # 15
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d17, None),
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

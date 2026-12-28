"""US11789247B2/example-6: zoom lens, 11 elements, 6 to 17.7 mm, f/2.88 to 4.63. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d21
    1: (6.0, 2.88, 47.2, 13.66, 1.75, 3.04, 6.17),
    2: (9.68, 3.55, 37.77, 6.31, 4.47, 6.26, 5.38),
    3: (17.7, 4.63, 24.03, 1.19, 8.66, 13.91, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -3.09011e-04, -2.63028e-06, -2.28712e-07, 5.66325e-09, -1.13428e-10),
    10: (0.0, -7.27532e-05, -4.31905e-07, 3.97968e-08, -1.80914e-09, 0.0),
    11: (0.0, 1.62323e-04, -1.35545e-06, 3.64737e-08, -1.79186e-09, 0.0),
    19: (0.0, 1.60864e-04, -2.91579e-06, 9.20228e-08, -2.14039e-09, 0.0),
}  # fmt: skip


def rows(d8, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.349, 0.8, (1.883, 40.8)),  # 1
        (7.466, 2.6, None),
        (14.429, 0.7, (1.59201, 67)),
        (7.083, 3.98, None),
        (-14.502, 0.5, (1.497, 81.5)),  # 5
        (103.808, 0.1, None),
        (24.117, 1.66, (2.00069, 25.5)),
        (-220.82, d8, None),
        (0.0, 0.5, None),  # 9: stop
        (8.782, 2.56, (1.76802, 49.2)),  # 10
        (-29.057, 1.41, None),
        (-23.872, 0.4, (1.883, 40.8)),
        (6.752, 2.85, (1.497, 81.5)),
        (-19.076, 0.15, None),
        (16.287, 0.4, (1.91082, 35.3)),  # 15
        (8.035, 3.33, (1.497, 81.5)),
        (-12.166, d17, None),
        (102.415, 0.4, (1.59201, 67)),
        (13.404, d19, None),
        (258.282, 2.16, (1.72916, 54.7)),  # 20
        (-25.288, d21, None),
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 1.2, None),  # 25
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

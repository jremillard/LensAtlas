"""US10473901B2/example-8: zoom lens, 20 elements, 24.77 to 67.85 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d29, d36, d39
    1: (24.77, 2.9, 42.4, 49.018, 3.2, 18.873, 1.5, 40.016),
    2: (47.5, 2.9, None, 12.518, 18.355, 9.373, 10.95, 40.02),
    3: (67.85, 2.9, None, 1.8, 30.7, 1.9, 18.413, 40.085),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.384, 2.66465e-06, -1.34312e-10, -5.72743e-14),
    3: (2.5, -9.48227e-07, -3.38888e-10, 0.0),
    26: (-29.0, 3.11252e-07, -7.78416e-10, 0.0),
    30: (-7.0, -1.99894e-06, 1.27933e-09, 0.0),
}  # fmt: skip


def rows(d7, d18, d29, d36, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (171.22378, 2.9, (1.74389, 49.5)),  # 1
        (29.77139, 12.208, None),
        (-2272.734, 0.38, (1.56093, 36.6)),
        (-400.0, 2.1, (1.755, 52.3)),
        (59.96509, 0.2, None),  # 5
        (50.35816, 7.0, (1.902, 25.3)),
        (111.56759, d7, None),
        (0.0, 0.2, None),
        (82.35931, 3.1, (1.75, 51)),
        (869.55661, 3.243, None),  # 10
        (65.7066, 4.15, (1.7725, 49.6)),
        (-400.15117, 0.889, None),
        (-142.76803, 1.55, (1.902, 25.3)),
        (49.72103, 1.379, None),
        (78.21406, 4.0, (1.7725, 49.6)),  # 15
        (-195.63433, 7.835, None),
        (58.26284, 5.676, (1.816, 46.6)),
        (-346.07444, d18, None),
        (0.0, 2.0, None),  # 19: stop
        (-140.0, 1.2, (1.7725, 49.6)),  # 20
        (36.40792, 4.11, None),
        (-39.80791, 1.2, (1.72916, 54.7)),
        (-59.45079, 0.1, None),
        (69.32659, 3.085, (1.84666, 23.8)),
        (-134.48153, 0.93, None),  # 25
        (-251.99331, 1.1, (1.7725, 49.6)),
        (63.185, 0.868, None),
        (59.71324, 2.131, (1.86, 24.2)),
        (100.0, d29, None),
        (-900.0, 3.663, (1.55332, 71.7)),  # 30
        (-54.1844, 0.1, None),
        (84.94639, 5.806, (1.603, 65.5)),
        (-60.43832, 0.2, None),
        (278.20778, 6.81, (1.6516, 58.5)),
        (-32.56689, 1.4, (1.902, 28.5)),  # 35
        (191.68646, d36, None),
        (132.64391, 1.4, (1.83, 34)),
        (61.28313, 3.734, (1.59319, 67.9)),
        (735.0, d39, None),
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

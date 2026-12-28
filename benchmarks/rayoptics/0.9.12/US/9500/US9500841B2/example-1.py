"""US9500841B2/example-1: zoom lens, 8 elements, 5.1 to 19.89 mm, f/2.06 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (5.1, 2.06, 40.5, 18.67, 4.72, 3.02, 1.17),
    2: (10.09, 3.33, 19.77, 10.28, 3.01, 13.63, 0.66),
    3: (19.89, 4.94, 10.26, 1.0, 5.33, 20.96, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.76207e-05, 1.07789e-06, 0.0, 0.0),
    2: (0.0, -6.11238e-04, 8.19472e-07, -9.3422e-08, 0.0),
    8: (0.0, -1.32252e-04, -1.0512e-06, 0.0, 0.0),
    9: (0.0, 2.00471e-04, -1.41408e-06, 1.61251e-08, 0.0),
    15: (0.0, 3.408e-04, -1.74875e-05, 1.1955e-06, 0.0),
    16: (0.0, 3.66164e-04, -2.04341e-05, 1.51914e-06, 0.0),
    18: (-0.643, 3.79772e-03, -1.76528e-04, 5.12058e-06, -6.43661e-08),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19.996, 0.88, (1.6935, 53.21)),  # 1
        (7.242, 2.04, None),
        (0.0, 8.8, (1.83481, 42.71)),
        (0.0, 0.83, None),
        (30.343, 1.88, (1.84666, 23.78)),  # 5
        (314.221, d6, None),
        (0.0, 0.3, None),  # 7: stop
        (8.846, 3.01, (1.497, 81.61)),
        (-19.703, 0.2, None),
        (12.828, 2.12, (1.51633, 64.14)),  # 10
        (-40.316, 1.84, (1.883, 40.76)),
        (7.472, 0.6, None),
        (10.995, 2.64, (1.497, 81.61)),
        (-13.641, d14, None),
        (32.583, 0.8, (1.52542, 55.78)),  # 15
        (7.0, d16, None),
        (177.038, 2.31, (1.52542, 55.78)),
        (-5.8, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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

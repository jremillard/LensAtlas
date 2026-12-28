"""US9261681B2/example-2: zoom lens, 8 elements, 3.69 to 24.5 mm, f/2.88 to 6.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.8, 17.3, 0.83, 1.01, 4.94),
    2: (13.34, 4.48, 16.2, 1.66, 11.2, 1.55, 4.52),
    3: (24.5, 6.08, 8.99, 0.5, 10.16, 15.79, 1.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (10945.0, -1.78649e-04, 4.76695e-06, -5.81082e-08, 1.63519e-10),
    2: (-1.6617, 6.905e-04, -8.94445e-06, 3.7994e-07, -7.88288e-09),
    6: (-0.158905, -1.80379e-04, -1.24607e-05, 2.12461e-06, -2.53426e-07),
    7: (-5620.61, 5.47945e-04, -2.95637e-06, 1.50545e-06, -2.79103e-07),
    12: (0.265453, 2.07077e-05, -1.71189e-05, -2.30352e-07, -2.07492e-08),
    17: (7.54993, 4.81429e-04, -2.33259e-05, 8.92141e-07, -1.64612e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1031.421, 0.7, (1.85135, 40.1)),  # 1
        (4.943, 2.17, None),
        (9.939, 1.36, (2.14352, 17.8)),
        (17.376, d4, None),
        (0.0, -0.3, None),  # 5
        (6.799, 1.55, (1.83441, 37.3)),
        (-453.322, 0.2, None),
        (7.637, 0.79, (1.497, 81.5)),
        (22.491, 0.4, (1.92286, 20.9)),
        (5.112, 1.39, None),  # 10
        (-27.962, 1.08, (1.55332, 71.7)),
        (-5.989, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (28.99, 0.7, (1.48749, 70.2)),
        (9.61, d15, None),  # 15
        (18.286, 1.6, (1.58313, 59.4)),
        (-27.971, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.15, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

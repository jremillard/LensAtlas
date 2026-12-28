"""US9086560B2/example-1: zoom lens, 15 elements, 15.7 to 23.56 mm, f/2.11 to 2.34. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d11, d13, d16, d20, d25, d30
    1: (15.7, 2.11, 39.7, 41.72, 2.0, 26.79, 1.2, 5.21, 1.0, 7.089559),
    2: (19.31, 2.23, 34.0, 22.44, 7.34, 27.56, 4.28, 4.78, 11.52, 6.999729),
    3: (23.56, 2.34, 29.0, 5.22, 11.47, 26.81, 9.17, 2.87, 22.38, 6.887121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.17103e-06, -5.6043e-09, 6.08849e-12, -3.74125e-15, 1.32338e-18),
    3: (0.0, -4.10143e-06, 1.70376e-09, 3.97816e-13, -1.03186e-14, 1.07533e-17),
}  # fmt: skip


def rows(d9, d11, d13, d16, d20, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (219.488, 3.0, (1.51633, 64.1)),  # 1
        (31.357, 16.34, None),
        (68.116, 3.28, (1.7725, 49.6)),
        (29.195, 14.77, None),
        (-30.98, 1.8, (1.59522, 67.7)),  # 5
        (146.872, 4.88, None),
        (190.933, 2.0, (1.92286, 18.9)),
        (75.488, 8.97, (1.72047, 34.7)),
        (-44.004, d9, None),
        (66.457, 3.83, (1.48749, 70.2)),  # 10
        (520.687, d11, None),
        (110.783, 3.27, (1.80809, 22.8)),
        (-559.048, d13, None),
        (335.957, 5.16, (1.51633, 64.1)),
        (-26.312, 3.5, (1.883, 40.8)),  # 15
        (-39.169, d16, None),
        (0.0, 0.75, None),  # 17: stop
        (-66.375, 1.3, (1.85026, 32.3)),
        (26.831, 5.44, (1.51633, 64.1)),
        (-47.104, d20, None),  # 20
        (-23.871, 1.5, (1.85026, 32.3)),
        (93.367, 6.45, (1.51633, 64.1)),
        (-29.986, 0.5, None),
        (156.797, 10.05, (1.43875, 94.9)),
        (-30.236, d25, None),  # 25
        (77.314, 5.3, (1.80809, 22.8)),
        (-302.74, 2.75, None),
        (0.0, 37.84, (1.51633, 64.1)),
        (0.0, 19.5, (1.80518, 25.4)),
        (0.0, d30, None),  # 30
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

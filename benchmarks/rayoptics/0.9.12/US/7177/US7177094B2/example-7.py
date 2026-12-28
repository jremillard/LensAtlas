"""US7177094B2/example-7: zoom lens, 9 elements, 6.006 to 14.497 mm, f/2.82 to 4.3. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.00574, 2.8248, 32.7, 13.57761, 1.39965, 7.23336),
    2: (9.32712, 3.531, 21.5, 7.20846, 9.6381, 5.38063),
    3: (14.49692, 4.2987, 13.9, 1.49942, 5.8179, 14.89331),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -1.4911e-05, -1.165e-06, 4.2491e-09),
    10: (0.0, -2.3339e-04, -2.6427e-06, -2.6924e-07),
    19: (0.0, 1.809e-04, 4.123e-06, -1.2807e-07),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.2933, 1.2, (1.7859, 44.2)),  # 1
        (9.1188, 2.9, None),
        (0.0, 12.5, (1.7859, 44.2)),
        (0.0, 0.3, None),
        (580.7411, 0.9, (1.58267, 46.42)),  # 5
        (7.7517, 0.44, None),
        (8.2515, 1.9, (1.84666, 23.78)),
        (15.6144, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (5.7808, 2.5, (1.7432, 49.34)),  # 10
        (13.0, 0.7, (1.84666, 23.78)),
        (5.2982, 0.8, None),
        (14.1056, 1.5, (1.72916, 54.68)),
        (-27.2119, d14, None),
        (13.789, 1.4, (1.48749, 70.23)),  # 15
        (20.8162, d16, None),
        (100.9793, 0.8, (1.84666, 23.78)),
        (13.5, 2.1, (1.8061, 40.92)),
        (-25.2224, 0.66, None),
        (0.0, 1.44, (1.54771, 62.84)),  # 20
        (0.0, 0.8, None),
        (0.0, 0.6, (1.51633, 64.14)),
        (0.0, 1.3601, None),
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

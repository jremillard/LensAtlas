"""US9602733B2/example-3: zoom lens, 7 elements, 12.62 to 36.34 mm, f/3.79 to 6.79. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (12.62, 3.79, 45.195, 21.53, 2.12, 4.94),
    2: (21.41, 4.89, None, 8.08, 5.14, 10.0),
    3: (36.34, 6.79, None, 0.3, 9.04, 19.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.996, 2.27255e-05, 0.0, 0.0),
    5: (0.0, -3.99721e-06, 0.0, 0.0),
    6: (0.0, 5.6934e-05, 0.0, 0.0),
    12: (0.0, 3.98988e-05, -9.37734e-07, -7.70573e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (552.578, 1.0, (1.883, 40.76)),  # 1
        (10.779, 5.61, None),
        (24.113, 3.2, (1.92286, 18.9)),
        (55.21, d4, None),
        (13.515, 3.42, (1.7432, 49.34)),  # 5
        (126.166, 1.5, None),
        (0.0, 2.27, None),  # 7: stop
        (22.477, 0.8, (1.80518, 25.42)),
        (7.324, 3.33, (1.51823, 58.9)),
        (-22.64, d10, None),  # 10
        (-60.815, 0.8, (1.497, 81.61)),
        (14.816, d12, None),
        (80.719, 3.5, (1.72916, 54.68)),
        (-49.232, 12.34, None),
        (0.0, 2.5, (1.51633, 64.14)),  # 15
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

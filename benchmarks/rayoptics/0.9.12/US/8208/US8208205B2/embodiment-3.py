"""US8208205B2/embodiment-3: zoom lens, 5 elements, 6.45 to 18.38 mm, f/3.29 to 5.6. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.45, 3.29, 31.03, 12.93, 8.23, 0.998697),
    2: (12.42, 4.43, 17.35, 3.51, 12.39, 0.99578),
    3: (18.38, 5.6, 11.92, 0.2, 16.54, 1.010903),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.69839, 2.32329e-04, 7.87516e-07, 5.28903e-08, -3.49647e-10),
    5: (-0.0164111, 2.67855e-04, 5.6799e-05, -1.13576e-06, 5.81917e-07),
    6: (0.0, 2.23721e-03, 0.0, 0.0, 0.0),
    8: (-0.166762, 1.14342e-03, 1.63248e-04, -1.56668e-05, 5.16928e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-98.995, 0.7, (1.90366, 31.3)),  # 1
        (7.02, 1.51, None),
        (10.93, 1.4, (2.14352, 17.8)),
        (22.217, d4, None),
        (4.891, 1.8, (1.8061, 40.4)),  # 5: stop
        (-10.415, 0.06, None),
        (-16.162, 1.0, (1.83917, 23.9)),
        (5.97, 0.75, None),
        (-6.129, 0.7, (1.48749, 70.2)),
        (-4.268, d10, None),  # 10
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, d12, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

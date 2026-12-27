"""US8189074B2/embodiment-24: zoom lens, 12 elements, 14.359 to 43.467 mm, f/3.6 to 5.75. RayOptics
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
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d8, d13, d17, d21
    1: (14.3587, 3.60081, 40.8109, 23.5922, 2.46, 2.8, 10.1976, 14.943431),
    2: (24.4033, 4.70042, None, 9.5594, 3.2254, 8.7329, 7.6335, 19.131368),
    3: (43.467, 5.75085, None, 1.5003, 2.725, 20.5297, 2.0, 25.237675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.27752e-05, 2.49201e-07, 2.40244e-09, 6.33394e-12),
    8: (0.0, 1.49695e-04, 6.31479e-07, 2.46035e-08, -7.51934e-11),
    19: (0.0, 2.04195e-05, 2.02892e-07, -5.02541e-09, 3.22068e-11),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.172, 1.1, (1.84337, 40.7)),  # 1
        (13.1338, 5.9577, None),
        (-98.4934, 0.8, (1.8042, 46.5)),
        (23.8129, 0.5433, None),
        (19.946, 2.4726, (1.94595, 18)),  # 5
        (48.0508, d6, None),
        (13.2689, 5.0, (1.78964, 41.9)),
        (16.1309, d8, None),
        (16.6639, 0.7, (1.93637, 19.8)),
        (9.4905, 0.01, (1.56732, 42.8)),  # 10
        (9.4905, 2.6473, (1.72916, 54.7)),
        (-82.7418, 0.712, None),
        (0.0, d13, None),  # 13: stop
        (-52.6165, 0.6, (1.80621, 32.4)),
        (12.0322, 0.01, (1.56732, 42.8)),  # 15
        (12.0322, 2.0004, (1.84666, 23.8)),
        (40.336, d17, None),
        (25.9978, 4.1177, (1.70226, 48.7)),
        (-15.8915, 1.6043, None),
        (-13.3578, 0.8, (1.8042, 46.5)),  # 20
        (-69.4692, d21, None),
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

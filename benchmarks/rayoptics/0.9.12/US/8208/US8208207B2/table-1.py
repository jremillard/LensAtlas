"""US8208207B2/table-1: zoom lens, 5 elements, 4.043 to 19.609 mm, f/3.5 to 5.95. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.043, 3.5, 51.9, 12.867, 2.671, 2.73, 0.586836),
    2: (11.961, 6.317, 18.7, 2.787, 11.88, 1.975, 0.577658),
    3: (19.609, 5.95, 11.8, 0.676, 19.802, 1.65, 0.565837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.15e-03, -3.445e-05, 3.067e-07, 0.0),
    2: (0.0, 7.822e-05, 6.137e-05, -3.078e-06, 0.0),
    3: (0.0, -1.709e-03, 6.876e-05, -2.105e-07, 0.0),
    4: (0.0, -1.539e-03, 6.483e-05, -3.518e-06, 4.908e-08),
    6: (0.0, -2.708e-04, 7.621e-05, 8.973e-06, -2.541e-07),
    7: (0.0, 4.792e-03, -7.778e-05, -3.044e-05, -1.369e-06),
    8: (0.0, -7.574e-03, 8.447e-04, -2.67e-04, 1.269e-06),
    9: (0.0, -1.3e-02, 1.876e-03, -6.454e-04, 5.676e-05),
    10: (0.0, -2.907e-05, 2.663e-05, -1.671e-06, -9.392e-08),
    11: (0.0, 4.846e-04, 2.346e-05, -2.254e-06, -5.106e-08),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-99.817, 0.653, (1.80139, 45.5)),  # 1
        (5.592, 1.623, None),
        (8.881, 1.413, (2.00178, 19.3)),
        (14.522, d4, None),
        (0.0, 0.6, None),  # 5: stop
        (3.531, 2.163, (1.61881, 63.8)),
        (-19.275, 0.156, None),
        (4.911, 0.65, (1.84666, 23.8)),
        (2.542, d9, None),
        (-187.726, 1.516, (1.54358, 55.7)),  # 10
        (-8.864, d11, None),
        (0.0, 0.4, (1.5168, 64.2)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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

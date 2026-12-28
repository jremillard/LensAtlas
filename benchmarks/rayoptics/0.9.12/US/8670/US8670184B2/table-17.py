"""US8670184B2/table-17: zoom lens, 5 elements, 4.8 to 27.82 mm, f/3.8 to 6.6. RayOptics 0.9.12.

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
    1: (4.8, 3.8, 39.5, 20.154, 3.013, 3.622, 0.590503),
    2: (12.0, 6.1, 17.9, 5.966, 11.269, 3.396, 0.593203),
    3: (27.82, 6.6, 7.9, 0.67, 28.488, 2.63, 0.605394),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.607e-05, -8.442e-06, 3.249e-07, -1.153e-09),
    4: (0.0, -3.042e-04, -8.167e-06, 3.862e-07, -5.089e-09),
    6: (1.092, -7.932e-04, -2.081e-05, -5.266e-06, 0.0),
    7: (0.0, 3.055e-03, -3.256e-04, 1.35e-05, 0.0),
    8: (0.0, 1.693e-06, -7.292e-05, -1.479e-05, 1.27e-06),
    9: (0.329, -6.316e-03, 3.471e-04, -1.236e-04, -1.49e-06),
    10: (0.0, 3.7e-04, 4.559e-06, -3.505e-07, 1.265e-08),
    11: (0.0, 5.907e-04, 2.195e-06, -4.946e-07, 1.702e-08),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-133.49, 0.65, (1.72916, 54.7)),  # 1
        (7.232, 2.049, None),
        (15.956, 2.0, (1.63548, 23.9)),
        (63.854, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.819, 2.102, (1.4971, 81.6)),
        (-10.311, 0.05, None),
        (7.235, 2.38, (1.63548, 23.9)),
        (3.152, d9, None),
        (36.128, 1.98, (1.54358, 55.7)),  # 10
        (-15.359, d11, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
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

"""US11221463B2/example-5: zoom lens, 14 elements, 8.15 to 24.51 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d11, d21
    1: (8.15, 4.08, 57.07, 25.83, 23.3, 1.0),
    2: (14.14, 4.08, None, 8.69, 14.36, 15.95),
    3: (24.51, 4.08, None, 2.0, 4.72, 37.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.15752e-05, -5.74948e-08, 6.26669e-11, -3.53264e-13),
    4: (-0.763, -9.34634e-06, 3.69675e-08, -7.49656e-10, 1.01367e-12),
    10: (0.0, -7.98686e-06, 9.90871e-08, 0.0, 0.0),
    11: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    13: (0.0, -1.69409e-05, -1.73022e-08, -2.80686e-10, 0.0),
    14: (0.0, 2.09498e-05, -5.10466e-08, 6.19485e-12, 0.0),
    22: (0.0, 3.73317e-05, -8.88133e-08, 0.0, 0.0),
    23: (0.0, 6.43976e-05, -1.82148e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.251, 2.4, (1.7725, 49.6)),  # 1
        (19.683, 1.82, None),
        (19.397, 2.03, (1.7432, 49.34)),
        (11.656, 12.98, None),
        (-50.99, 1.8, (1.437, 95.1)),  # 5
        (44.992, 4.8, (1.90043, 37.37)),
        (-66.245, 1.5, None),
        (-33.708, 1.0, (1.59522, 67.74)),
        (155.837, d9, None),
        (34.594, 2.5, (1.55332, 71.68)),  # 10
        (-2616.25, d11, None),
        (0.0, 1.3, None),  # 12: stop
        (16.181, 5.73, (1.497, 81.54)),
        (-54.737, 2.07, None),
        (26.845, 1.45, (1.437, 95.1)),  # 15
        (122.794, 1.0, (1.816, 46.62)),
        (15.549, 0.79, None),
        (37.655, 3.94, (1.497, 81.61)),
        (-11.558, 0.9, (1.816, 46.62)),
        (40.5, 4.41, (1.54072, 47.23)),  # 20
        (-15.125, d21, None),
        (63.681, 4.8, (1.4971, 81.56)),
        (-32.121, 1.0, None),
        (-26.3, 1.5, (2.001, 29.13)),
        (-41.916, 15.95, None),  # 25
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

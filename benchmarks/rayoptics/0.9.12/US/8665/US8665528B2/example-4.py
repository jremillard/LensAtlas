"""US8665528B2/example-4: zoom lens, 6 elements, 3.78 to 19.4 mm, f/2.88 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (3.78, 2.88, 42.09, 13.1, 3.95, 3.09, 0.776477),
    2: (11.59, 5.14, 18.48, 2.48, 13.99, 3.1, 0.798871),
    3: (19.4, 6.08, 11.3, 0.42, 24.03, 3.12, 0.809294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (17.9697, 4.65889e-05, -8.87048e-07, 1.54431e-08, -9.71293e-10, 5.50899e-12, 0.0),
    2: (-0.921491, 6.51932e-04, 4.5925e-06, 2.94972e-07, 1.1417e-08, -7.75143e-10, 6.97497e-13),
    5: (-0.659728, 2.15749e-04, -1.96571e-05, -8.66399e-07, 0.0, 3.51503e-09, 0.0),
    8: (-9.11569, -1.84052e-03, 2.67416e-04, -1.87259e-05, 0.0, 0.0, 0.0),
    9: (4.02986, -6.15745e-04, 2.13941e-04, -2.15824e-05, -1.1925e-08, 0.0, 0.0),
    11: (-138.433, 5.53869e-04, -5.26681e-05, 3.16059e-06, 0.0, -9.8169e-10, 0.0),
    12: (14.4537, 7.69116e-04, -3.03137e-05, 2.5815e-06, 0.0, 9.35952e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.211, 0.7, (2.03972, 40.4)),  # 1
        (4.701, 1.62, None),
        (7.481, 1.32, (2.10205, 16.8)),
        (12.108, d4, None),
        (4.48, 2.09, (1.85135, 40.1)),  # 5
        (-17.619, 0.47, (1.80518, 25.5)),
        (3.782, 0.55, None),
        (14.413, 1.27, (1.55332, 71.7)),
        (-7.155, 0.19, None),
        (0.0, d10, None),  # 10: stop
        (40.761, 1.4, (1.58313, 59.5)),
        (-18.847, d12, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, d14, None),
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

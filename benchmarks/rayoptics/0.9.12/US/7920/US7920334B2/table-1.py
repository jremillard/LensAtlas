"""US7920334B2/table-1: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.82 to 6.07. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18
    1: (5.15, 2.82, 38.51, 14.15193, 4.92724, 0.599866),
    2: (9.3, 3.76, None, 6.09446, 9.39004, 0.59972),
    3: (19.4, 6.07, None, 0.88877, 20.2513, 0.599142),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8643, 2.1881e-04, 4.5965e-06, -1.606e-07, 2.5421e-09),
    6: (-0.3971, -2.7304e-05, 2.2603e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.6817, 1.2, (1.80139, 45.46)),  # 1
        (4.6546, 2.45, None),
        (9.4043, 1.8, (1.84666, 23.78)),
        (21.4805, d4, None),
        (0.0, -0.4, None),  # 5: stop
        (5.9519, 1.4, (1.79112, 45.21)),
        (46.7559, 0.1, None),
        (5.329, 1.55, (1.71999, 50.24)),
        (-6438.2656, 0.4, (2.0033, 28.27)),
        (3.6201, 0.6, None),  # 10
        (19.9676, 1.35, (1.48749, 70.45)),
        (-11.7764, d12, None),
        (15.6366, 1.45, (1.603, 65.47)),
        (-160.2862, 2.14786, None),
        (0.0, 0.25, (1.5168, 64.12)),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, d18, None),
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

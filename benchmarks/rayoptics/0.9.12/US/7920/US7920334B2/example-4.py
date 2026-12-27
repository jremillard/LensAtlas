"""US7920334B2/example-4: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.78 to 5.83. RayOptics 0.9.12.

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
    1: (5.15, 2.78, 38.49, 15.33659, 4.80184, 0.604618),
    2: (10.1, 3.84, None, 5.70537, 9.7419, 0.608863),
    3: (19.4, 5.83, None, 0.9018, 19.02324, 0.620545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8687, 2.2915e-04, 3.9247e-06, -8.395e-08, 8.0329e-10),
    6: (-1.6468, 5.5254e-04, -4.1667e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.1848, 1.2, (1.8208, 42.71)),  # 1
        (4.8368, 2.15, None),
        (9.2127, 2.0, (1.84666, 23.78)),
        (23.1214, d4, None),
        (0.0, -0.4, None),  # 5: stop
        (6.4056, 1.5, (1.76802, 49.23)),
        (0.0, 0.1, None),
        (4.9076, 1.5, (1.67, 57.36)),
        (-41.4948, 0.4, (1.90366, 31.31)),
        (3.4963, 0.65, None),  # 10
        (176.4834, 1.35, (1.49782, 82.56)),
        (-11.8352, d12, None),
        (15.0, 1.5, (1.603, 65.47)),
        (-158.5718, 1.83168, None),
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

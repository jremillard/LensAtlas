"""US8902510B2/table-25: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d18, d22
    1: (5.14, 2.8, 46.5, 23.214, 8.541, 0.529619),
    2: (10.01, 4.6, 25.6, 7.158, 14.028, 0.528808),
    3: (14.86, 4.5, 17.6, 1.625, 19.494, 0.52777),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.249e-05, 0.0, 0.0),
    4: (0.0, 3.62e-05, 0.0, 0.0),
    12: (0.0, -5.518e-04, -2.019e-05, 0.0),
    13: (0.0, -4.738e-04, -2.935e-05, 4.923e-07),
    17: (0.0, 4.3e-04, -1.017e-05, 0.0),
    18: (0.0, 8.541e-04, 1.609e-05, 0.0),
}  # fmt: skip


def rows(d8, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.83, 1.637, (1.7725, 49.6)),  # 1
        (11.916, 2.427, None),
        (35.08, 1.2, (1.75501, 51.2)),
        (10.97, 2.422, None),
        (54.804, 1.2, (1.72916, 54.7)),  # 5
        (13.355, 4.078, None),
        (19.133, 2.326, (1.84666, 23.8)),
        (56.141, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (7.183, 2.148, (1.48749, 70.4)),  # 10
        (61.161, 0.5, None),
        (20.601, 1.697, (1.497, 81.6)),
        (-41.681, 0.262, None),
        (20.23, 2.463, (1.497, 81.6)),
        (-7.342, 1.0, (1.8061, 40.7)),  # 15
        (10.74, 0.61, None),
        (19.1, 1.717, (1.55332, 71.7)),
        (-19.802, d18, None),
        (0.0, 0.55, (1.5168, 64.2)),
        (0.0, 2.02, None),  # 20
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d22, None),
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

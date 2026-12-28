"""US8824059B2/table-1: zoom lens, 9 elements, 5.14 to 14.83 mm, f/2.8 to 4.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 45.9, 6.822, 22.449, 9.264, 0.528952),
    2: (10.0, 3.7, 25.5, 5.367, 6.704, 15.248, 0.52583),
    3: (14.83, 4.6, 17.6, 5.091, 1.333, 20.989, 0.524296),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.45e-05, -5.227e-07, 1.614e-10),
    11: (0.0, -6.956e-05, -1.346e-06, 0.0),
    12: (0.0, 3.684e-04, -7.856e-06, 2.109e-07),
    16: (0.0, 5.583e-04, -1.339e-05, 0.0),
    17: (0.0, 6.541e-04, 7.907e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.132, 1.637, (1.7725, 49.6)),  # 1
        (18.306, 0.2, (1.52972, 42.7)),
        (13.856, 1.2, None),
        (24.439, 1.2, (1.8042, 46.5)),
        (12.884, 2.273, None),  # 5
        (88.391, 1.2, (1.7493, 51.1)),
        (10.266, d7, None),
        (20.063, 2.343, (1.84666, 23.8)),
        (67.827, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.723, 6.242, (1.49283, 82.7)),
        (-51.491, 0.256, None),
        (15.679, 2.216, (1.497, 81.6)),
        (-14.245, 2.02, (1.834, 37.3)),
        (10.242, 0.271, None),  # 15
        (13.326, 2.256, (1.51885, 65.8)),
        (-19.493, d17, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, d21, None),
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

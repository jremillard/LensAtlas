"""US8587875B2/embodiment-2: zoom lens, 7 elements, 5.15 to 20.7 mm, f/2.71 to 6.22. RayOptics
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
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18
    1: (5.15, 2.71, 38.56, 13.0216, 4.6767, 0.599827),
    2: (10.3, 3.87, None, 4.9599, 10.0409, 0.599673),
    3: (20.7, 6.22, None, 0.9095, 20.8735, 0.599325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-28.7837, 6.1239e-05, 0.0, 0.0, 0.0),
    2: (-0.8679, 2.4292e-04, 1.1684e-05, -1.3127e-07, 5.0183e-09),
    6: (-0.7172, 1.8073e-04, -1.301e-06, 0.0, 0.0),
    7: (-45.5246, 4.6404e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.3692, 0.9, (1.80139, 45.46)),  # 1
        (4.2913, 2.3, None),
        (7.6279, 1.75, (1.80809, 22.79)),
        (13.1294, d4, None),
        (0.0, -0.4, None),  # 5: stop
        (6.212, 1.4, (1.78676, 45.19)),
        (70.7134, 0.1, None),
        (4.856, 1.6, (1.755, 52.29)),
        (0.0, 0.4, (2.0033, 28.27)),
        (3.3761, 0.65, None),  # 10
        (20.0864, 1.3, (1.5327, 56.19)),
        (-14.2963, d12, None),
        (19.4357, 1.5, (1.62299, 58.22)),
        (-38.2788, 1.7484, None),
        (0.0, 0.21, (1.5168, 64.12)),  # 15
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

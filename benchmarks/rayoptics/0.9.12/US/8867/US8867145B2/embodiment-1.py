"""US8867145B2/embodiment-1: zoom lens, 12 elements, 14.401 to 40.524 mm, f/3.62 to 5.71. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d22
    1: (14.4006, 3.62154, 39.8141, 0.4, 4.2923, 11.8713, 24.098818),
    2: (24.1581, 4.6473, None, 7.7101, 3.6969, 6.1526, 32.834354),
    3: (40.5238, 5.71166, None, 15.6769, 4.6923, 1.6, 44.274686),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, 1.33886e-04, 3.2457e-06, -7.64286e-08),
    19: (0.0, 1.15737e-04, 3.02082e-06, -8.18542e-08),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.0803, 1.2, (1.84666, 23.8)),  # 1
        (24.3599, 5.6319, (1.58913, 61.3)),
        (600.0, d3, None),
        (48.8556, 0.7, (1.7725, 49.6)),
        (8.6705, 4.654, None),  # 5
        (-284.5624, 0.7, (1.8042, 46.5)),
        (17.2295, 0.5394, None),
        (14.0087, 2.969, (1.84666, 23.8)),
        (124.0383, d9, None),
        (-28.8059, 0.7, (1.7725, 49.6)),  # 10
        (-96.3641, d11, None),
        (320.7614, 1.4746, (1.6968, 55.5)),
        (-49.6244, 1.95, None),
        (0.0, 0.9, None),  # 14: stop
        (16.6481, 3.2012, (1.6968, 55.5)),  # 15
        (-14.4752, 0.7, (1.8061, 33.3)),
        (80.1865, 6.2432, None),
        (-81.8749, 1.5, (1.5436, 56)),
        (-32.8802, 2.9423, None),
        (21.6061, 4.6933, (1.5168, 64.2)),  # 20
        (-8.33, 0.7, (1.713, 53.9)),
        (-132.1018, d22, None),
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

"""US8908283B2/example-4: zoom lens, 10 elements, 29 to 91.7 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d7, d16, d18
    1: (29.0, 4.1, 38.3, 42.24, 2.34, 38.843763),
    2: (50.0, 4.5, None, 18.27, 6.68, 51.225157),
    3: (91.7, 5.8, None, 3.11, 15.01, 74.974129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-3.2368, -6.1562e-07, 5.4178e-09, -2.1299e-10, 9.1017e-13, -1.7805e-15),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.2009, 1.8, (1.90265, 35.7)),  # 1
        (19.0358, 8.5, None),
        (88.6772, 1.6, (1.7725, 49.6)),
        (52.8, 0.2, (1.55389, 38.1)),
        (43.1816, 2.75, None),  # 5
        (30.8314, 3.5, (2.14352, 17.8)),
        (41.6237, d7, None),
        (27.2269, 5.7, (1.62041, 60.3)),
        (-59.8727, 1.0, (1.801, 35)),
        (-561.2797, 1.5, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (21.3881, 6.75, (1.6516, 58.5)),
        (-34.0769, 5.0, (1.834, 37.2)),
        (14.8949, 1.5, None),
        (27.407, 4.0, (1.58144, 40.8)),  # 15
        (-67.019, d16, None),
        (-78.9307, 1.0, (1.5168, 64.1)),
        (-204.0294, d18, None),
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

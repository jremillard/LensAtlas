"""US8885265B2/embodiment-7: zoom lens, 6 elements, 5.211 to 19.202 mm, f/3.18 to 6.76. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2112, 3.17642, 37.3205, 11.4626, 3.7446, 2.9547, 0.430969),
    2: (10.0775, 4.48115, None, 4.4527, 8.6675, 2.4783, 0.41095),
    3: (19.2022, 6.76175, None, 0.5, 16.4628, 3.1365, 0.321145),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.76884e-04, 1.84567e-05, -1.28366e-05, 2.13253e-06, -1.75595e-07, 7.54326e-09, -1.30608e-10),
    4: (0.0, -7.21627e-04, -4.18052e-05, 2.30883e-06, -6.83542e-08, 1.30107e-09, 0.0, 0.0),
    9: (0.0, -3.78053e-03, 9.2373e-05, -1.6237e-04, 2.39315e-05, -2.65327e-07, 0.0, 0.0),
    11: (0.0, -4.76246e-05, -1.04771e-04, 1.43373e-05, -7.16892e-07, 1.20619e-08, 0.0, 0.0),
    12: (0.0, 3.43749e-04, -1.90347e-04, 2.20451e-05, -1.02586e-06, 1.66745e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.2234, 0.4, (1.72916, 54.7)),  # 1
        (4.9997, 1.553, None),
        (7.9986, 1.2951, (1.6355, 23.9)),
        (15.2149, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.4788, 1.6045, (1.72916, 54.7)),
        (-6.6404, 0.6138, (1.62004, 36.3)),
        (24.5194, 0.3624, None),
        (7.1781, 0.9809, (1.6355, 23.9)),
        (3.6628, d10, None),  # 10
        (44.9132, 1.5684, (1.5431, 56)),
        (-14.1508, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

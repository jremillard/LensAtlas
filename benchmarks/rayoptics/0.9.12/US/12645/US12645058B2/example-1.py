"""US12645058B2/example-1: zoom lens, 10 elements, 55.72 to 202.99 mm, f/5.19 to 7.28. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18
    1: (55.72, 5.19, 13.77, 14.77, 21.16, 4.61, 9.68, 33.31),
    2: (131.14, 6.53, 5.95, 44.38, 10.97, 1.01, 6.01, 50.77),
    3: (202.99, 7.28, 3.85, 57.83, 4.47, 1.0, 2.44, 60.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 5.54876e-05, 1.06102e-07, -1.2823e-09, 2.87863e-11, -3.2325e-14),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.825, 1.5, (1.91082, 35.2)),  # 1
        (33.201, 5.15, (1.497, 81.5)),
        (-334.892, d3, None),
        (-49.993, 0.8, (1.7725, 49.6)),
        (14.423, 2.23, (2.0509, 26.9)),  # 5
        (27.415, d6, None),
        (0.0, 0.38, None),  # 7: stop
        (20.369, 3.3, (1.48749, 70.2)),
        (-47.315, 4.76, None),
        (-17.892, 1.0, (1.84666, 23.9)),  # 10
        (-33.732, d11, None),
        (32.322, 3.39, (1.497, 81.5)),
        (-19.312, 0.82, None),
        (-26.496, 1.9, (1.5311, 55.9)),
        (-34.445, d15, None),  # 15
        (-218.57, 1.5, (1.89286, 20.4)),
        (-34.943, 0.7, (1.7725, 49.6)),
        (23.223, d18, None),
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

"""US8934177B2/embodiment-9: zoom lens, 13 elements, 15.45 to 72.75 mm, f/3.61 to 5.77. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (15.4499, 3.60557, 38.096, 1.0, 29.2061, 3.1, 8.0213, 14.948934),
    2: (33.5264, 5.151, None, 8.9724, 13.8201, 5.2181, 13.3165, 14.948606),
    3: (72.7498, 5.76827, None, 17.814, 2.0851, 8.2611, 13.167, 14.947533),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.6958e-06, 0.0),
    16: (0.0, 1.42517e-04, 0.0),
    17: (0.0, -1.94715e-05, -1.68147e-07),
    23: (0.0, -1.97231e-05, -1.00963e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.1076, 1.3, (1.84666, 23.8)),  # 1
        (21.7145, 7.4202, (1.72916, 54.7)),
        (540.134, 0.1, (1.5134, 52.9)),
        (779.2331, d4, None),
        (382.5264, 1.15, (1.91082, 35.2)),  # 5
        (11.9836, 5.0922, None),
        (-31.6073, 0.85, (1.6968, 55.5)),
        (48.0116, 0.15, None),
        (24.8393, 2.2618, (1.94595, 18)),
        (127.011, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (10.787, 2.3122, (1.71736, 29.5)),
        (16.0009, 0.15, None),
        (12.2079, 0.5, (1.90366, 31.3)),
        (7.1851, 4.6366, (1.5067, 70.5)),  # 15
        (165.5585, 2.1834, None),
        (34.0233, 3.0645, (1.587, 59.6)),
        (-11.4129, 0.5, (1.8061, 33.3)),
        (-19.5012, d19, None),
        (489.147, 0.6, (1.8045, 39.6)),  # 20
        (11.8643, d21, None),
        (56.9779, 3.9516, (1.5067, 70.5)),
        (-43.4499, d23, None),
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

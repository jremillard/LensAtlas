"""US9158092B2/embodiment-4: zoom lens, 15 elements, 17.51 to 82.451 mm, f/3.61 to 5.77. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d19, d24, d26
    1: (17.5101, 3.60541, 34.953, 1.0, 27.1147, 1.6593, 3.1, 16.2874, 14.949492),
    2: (37.994, 4.94459, None, 15.2321, 11.8628, 2.6791, 7.3339, 12.0534, 14.949657),
    3: (82.4515, 5.76831, None, 27.2073, 1.0, 1.5666, 11.9603, 7.4275, 14.94874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.71813e-06, -7.27512e-10, 0.0, 0.0),
    7: (0.0, 7.08869e-06, -1.79352e-07, 2.99404e-09, -2.30427e-11),
    15: (0.0, 8.05746e-05, 2.31496e-07, -7.31615e-10, 3.44991e-11),
    17: (0.0, -8.15426e-06, 2.3278e-07, -1.20133e-08, 2.22536e-10),
    26: (0.0, 7.79328e-06, -5.20215e-08, 3.54045e-11, 3.28593e-13),
}  # fmt: skip


def rows(d4, d10, d15, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.597, 1.2, (1.84666, 23.8)),  # 1
        (29.3488, 8.0699, (1.72916, 54.7)),
        (-503.4893, 0.1434, (1.5134, 52.9)),
        (-317.7339, d4, None),
        (-285.0915, 0.95, (1.91082, 35.2)),  # 5
        (12.8458, 3.827, None),
        (-34.4217, 1.2, (1.694, 56.3)),
        (31.3584, 0.15, None),
        (22.1539, 2.3761, (1.94595, 18)),
        (195.3236, d10, None),  # 10
        (13.5211, 3.0139, (1.68893, 31.2)),
        (66.9966, 0.15, None),
        (23.771, 0.6, (1.90366, 31.3)),
        (9.4947, 3.4658, (1.5067, 70.5)),
        (302.2169, d15, None),  # 15
        (0.0, 3.5, None),  # 16: stop
        (31.7969, 3.214, (1.587, 59.6)),
        (-10.6734, 0.5, (1.84666, 23.8)),
        (-19.1893, d19, None),
        (61.9157, 0.6, (1.91082, 35.2)),  # 20
        (13.2825, 2.1897, None),
        (-10.522, 0.5, (1.7725, 49.6)),
        (388.1775, 3.2046, (1.7495, 35)),
        (-12.1224, d24, None),
        (23.0437, 5.0341, (1.5067, 70.5)),  # 25
        (-317.4017, d26, None),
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

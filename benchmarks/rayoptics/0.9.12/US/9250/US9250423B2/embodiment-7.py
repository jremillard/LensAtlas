"""US9250423B2/embodiment-7: zoom lens, 12 elements, 45.4 to 144 mm, f/4.15 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.3999, 4.15203, 13.4858, 6.1971, 17.3907, 1.5112, 17.1882, 1.1633),
    2: (80.8499, 5.22315, 7.5561, 21.3946, 7.6502, 3.8338, 18.6043, 7.1651),
    3: (143.9999, 5.76501, 4.2749, 43.7901, 0.7044, 1.5118, 25.0617, 9.9754),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.35452e-05, 5.22629e-09, -4.0236e-10, 2.42184e-12),
    16: (0.0, 1.45765e-05, -2.71335e-07, 1.00628e-08, -1.15748e-10),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.6275, 1.1, (1.8061, 33.3)),  # 1
        (34.1869, 4.1758, (1.5168, 64.2)),
        (-266.4053, d3, None),
        (-126.5623, 0.7, (1.8061, 33.3)),
        (16.3702, 2.2609, (1.94595, 18)),  # 5
        (56.2397, 1.1246, None),
        (-54.9189, 0.7, (1.72825, 28.3)),
        (76.692, d8, None),
        (20.8252, 3.0573, (1.80998, 40.9)),
        (-106.0636, 0.257, None),  # 10
        (13.9685, 3.5347, (1.72916, 54.7)),
        (-202.8048, 1.4622, (2.001, 29.1)),
        (11.1795, 3.6799, None),
        (0.0, 2.1503, None),  # 14: stop
        (22.3195, 1.9502, (1.4971, 81.6)),  # 15
        (-70.7309, d16, None),
        (42.9509, 0.6, (1.7725, 49.6)),
        (17.7672, d18, None),
        (-22.2371, 0.7, (1.48749, 70.4)),
        (-57.6531, d20, None),  # 20
        (-70.4951, 2.2855, (1.84666, 23.8)),
        (-27.3542, 18.4702, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

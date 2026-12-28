"""US9588323B2/example-4: zoom lens, 30 elements, 25 to 125 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d30, d33
    1: (25.0, 2.9, 29.42, 5.09, 62.9, 11.67),
    2: (125.0, 2.9, 6.44, 70.95, 3.69, 5.02),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.18134e-08, 1.83903e-11, -3.29387e-15, -1.22476e-18, 8.25305e-22, -2.16062e-25, 2.41031e-29),
    8: (0.0, 2.38793e-07, -1.45251e-12, 1.91563e-15, -2.50886e-18, 2.4686e-22, 2.57993e-25, -7.69453e-29),
}  # fmt: skip


def rows(d20, d30, d33):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (432.767, 4.5, (1.7725, 49.6)),  # 1
        (65.993, 25.24, None),
        (-495.032, 4.2, (1.6516, 58.5)),
        (236.471, 1.02, None),
        (133.328, 9.67, (1.80809, 22.8)),  # 5
        (274.368, 7.29, None),
        (385.042, 8.55, (1.51633, 64.1)),
        (-892.608, 0.2, None),
        (343.814, 3.7, (1.801, 35)),
        (160.452, 1.59, None),  # 10
        (151.965, 17.24, (1.43387, 95.1)),
        (-238.649, 10.92, None),
        (198.14, 13.14, (1.497, 81.5)),
        (-330.967, 0.2, None),
        (178.187, 3.5, (1.801, 35)),  # 15
        (85.369, 3.02, None),
        (91.222, 24.71, (1.43875, 94.9)),
        (-145.677, 0.2, None),
        (836.245, 10.04, (1.60311, 60.6)),
        (-219.69, d20, None),  # 20
        (49.511, 2.0, (1.755, 52.3)),
        (34.913, 10.16, None),
        (-92.615, 2.0, (1.60311, 60.6)),
        (43.519, 8.36, None),
        (-60.23, 6.55, (1.72047, 34.7)),  # 25
        (-32.717, 0.19, None),
        (-32.207, 2.0, (1.618, 63.3)),
        (13059.72, 0.2, None),
        (92.582, 5.3, (1.72047, 34.7)),
        (-491.216, d30, None),  # 30
        (-80.261, 1.7, (1.7725, 49.6)),
        (147.719, 4.33, (1.84666, 23.8)),
        (-695.671, d33, None),
        (0.0, 2.7, None),  # 34: stop
        (1031.724, 5.78, (1.64, 60.1)),  # 35
        (-107.504, 0.2, None),
        (155.82, 5.82, (1.64, 60.1)),
        (-324.777, 0.2, None),
        (83.53, 9.6, (1.64, 60.1)),
        (-62.159, 1.94, (1.68893, 31.1)),  # 40
        (124.486, 0.2, None),
        (54.354, 6.08, (1.64, 60.1)),
        (144.925, 15.22, None),
        (-178.238, 5.85, (1.80518, 25.4)),
        (-39.251, 1.7, (1.7725, 49.6)),  # 45
        (62.221, 15.93, None),
        (39.932, 9.07, (1.43875, 94.9)),
        (-74.677, 7.02, None),
        (-147.149, 1.7, (1.883, 40.8)),
        (38.25, 8.1, (1.43875, 94.9)),  # 50
        (-87.205, 0.2, None),
        (59.175, 13.12, (1.43875, 94.9)),
        (-27.36, 1.7, (1.72047, 34.7)),
        (-117.714, 10.0, None),
        (68.728, 3.35, (2.10205, 16.8)),  # 55
        (117.289, 50.0, None),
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

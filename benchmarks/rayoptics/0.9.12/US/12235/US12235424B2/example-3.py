"""US12235424B2/example-3: zoom lens, 20 elements, 24.84 to 67.55 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d25, d29, d31, d33, d35, d39
    1: (24.84, 2.90026, 41.4639, 1.0, 29.7469, 4.6704, 2.0, 5.5973, 6.3695, 1.0, 0.963403),
    2: (40.8509, 2.90016, None, 13.2228, 11.3928, 2.32, 3.2451, 13.221, 4.9849, 4.2206, 0.965664),
    3: (67.5499, 2.9002, None, 33.6409, 0.5, 1.0, 3.9423, 19.2446, 3.1365, 9.4592, 0.949937),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (1.0, 5.04302e-06, -6.7794e-08, 4.50604e-10, -1.57659e-12, 2.1235e-15),
    10: (-1.0, -1.25658e-06, -7.3219e-08, 4.69479e-10, -1.71273e-12, 2.35825e-15),
    28: (1.0, -9.10543e-06, 1.31783e-07, -2.50735e-10, -1.20541e-12, 2.34014e-15),
    29: (1.0, 1.02879e-05, 1.52998e-07, -1.87035e-10, -1.11987e-12, 1.12628e-15),
    32: (-0.518313, -5.30524e-05, 3.35118e-07, -1.28447e-09, 2.56669e-12, -2.05168e-15),
    33: (0.247755, -5.72906e-05, 3.31891e-07, -1.31509e-09, 2.74655e-12, -2.36586e-15),
}  # fmt: skip


def rows(d6, d14, d25, d29, d31, d33, d35, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (255.3062, 1.8, (1.92286, 20.9)),  # 1
        (134.5647, 0.01, (1.56732, 42.8)),
        (134.5647, 3.7125, (1.8042, 46.5)),
        (252.8137, 0.3, None),
        (69.4038, 7.0983, (1.8042, 46.5)),  # 5
        (199.4402, d6, None),
        (105.6685, 1.5, (1.7725, 49.6)),
        (19.5378, 11.1238, None),
        (-69.996, 1.5, (1.80998, 40.9)),
        (105.6316, 1.1488, None),  # 10
        (104.4309, 8.0, (1.84666, 23.8)),
        (-71.8591, 2.9516, None),
        (-29.8154, 1.0, (1.48749, 70.4)),
        (-74.4956, d14, None),
        (0.0, 2.5, None),  # 15: stop
        (43.4846, 5.061, (1.92286, 20.9)),
        (621.73, 1.806, None),
        (32.1006, 5.2612, (1.497, 81.6)),
        (611.4094, 0.01, (1.56732, 42.8)),
        (611.4094, 1.0, (1.92119, 24)),  # 20
        (31.2176, 1.2347, None),
        (29.5113, 6.2998, (1.497, 81.6)),
        (-202.6003, 1.4505, None),
        (-53.6625, 1.3869, (1.84666, 23.8)),
        (286.327, d25, None),  # 25
        (28.675, 8.0361, (1.55032, 75.5)),
        (-49.0359, 0.5, None),
        (975.8386, 1.8, (1.80998, 40.9)),
        (2000.0, d29, None),
        (48.6921, 1.0, (1.8061, 40.7)),  # 30
        (31.7944, d31, None),
        (86.6189, 1.5, (1.68948, 31)),
        (31.4331, d33, None),
        (56.6839, 7.1653, (1.80809, 22.8)),
        (-57.4281, d35, None),  # 35
        (-66.3945, 1.1, (2.001, 29.1)),
        (407.8122, 21.2591, None),
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d39, None),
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

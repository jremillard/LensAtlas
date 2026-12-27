"""US12282143B2/example-36: zoom lens, 18 elements, 28.84 to 97.01 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d26
    1: (28.84, 4.12, 44.8, 1.02, 38.34, 0.93, 36.09),
    2: (97.01, 4.12, None, 38.36, 1.0, 24.44, 12.58),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.6602147e-06, -2.7051135e-09, -2.4422028e-12, 1.4104697e-14, -6.092934e-18, -1.0691896e-21, 7.1605419e-25, -5.9335582e-26, 7.5574308e-29),
    9: (0.0, -3.3695425e-06, 8.6075233e-09, -1.246731e-10, 4.6820459e-13, 3.762929e-16, -8.9339191e-18, -9.9634218e-22, 1.7310158e-22, -3.6410628e-25),
    17: (0.0, -3.0739664e-06, 5.623513e-09, -9.7619394e-12, -5.5430843e-15, 1.0601146e-16, 4.7556399e-20, -1.6388298e-21, 5.2798915e-25, -5.0429606e-27),
    18: (0.0, 6.8739135e-06, 5.1354605e-09, -7.6444583e-12, 2.3234733e-14, 6.1065421e-18, -2.3775546e-19, -2.1773334e-22, -1.3409521e-24, -3.0218469e-27),
    27: (0.0, 5.8064846e-07, 4.1041038e-09, 1.2626857e-12, 3.2070677e-14, -1.716402e-17, 4.6942156e-20, -2.8558323e-22, 1.6938822e-25, -3.5744545e-28),
    28: (0.0, 1.512936e-06, 1.3608535e-09, 7.9505831e-12, -2.7979158e-16, 4.0306711e-17, -2.8295626e-23, -1.1458916e-26, -4.9697836e-25, 7.6888054e-29),
}  # fmt: skip


def rows(d7, d15, d21, d26):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-357.483, 3.1007, (1.85883, 30)),  # 1
        (148.5398, 13.4893, (1.5941, 60.47)),
        (-182.0283, 0.0291, None),
        (140.1, 4.1882, (1.8485, 43.79)),
        (283.2333, 0.0291, None),  # 5
        (75.0876, 6.5716, (1.8485, 43.79)),
        (150.4212, d7, None),
        (334.0223, 2.4991, (1.8707, 40.73)),
        (21.8017, 14.6249, None),
        (-24.505, 1.4991, (1.437, 95.1)),  # 10
        (261.2102, 1.407, None),
        (-112.8844, 1.4996, (1.4139, 100.82)),
        (145.2443, 0.0291, None),
        (90.4686, 6.4713, (1.62588, 35.72)),
        (-59.2635, d15, None),  # 15
        (0.0, 1.891, None),  # 16: stop
        (38.9195, 6.8329, (1.4971, 81.56)),
        (-77.5584, 1.1631, None),
        (78.6643, 1.3503, (1.9165, 31.6)),
        (32.0271, 14.5336, (1.497, 81.61)),  # 20
        (-36.8746, d21, None),
        (-66.2457, 1.0007, (1.6567, 62.28)),
        (23.7897, 4.9864, (1.5927, 35.27)),
        (-46.9655, 0.0301, None),
        (-92.1881, 0.9998, (1.6956, 59.05)),  # 25
        (62.3381, d26, None),
        (-146.4241, 5.3294, (1.58313, 59.38)),
        (-42.0475, 0.0306, None),
        (311.6681, 9.9087, (1.43875, 94.66)),
        (-29.0747, 0.7757, None),  # 30
        (-27.4734, 1.7991, (1.8061, 33.27)),
        (301.4642, 0.553, None),
        (138.0062, 11.2463, (1.497, 81.61)),
        (-37.6244, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.05)),  # 35
        (0.0, 38.8614, None),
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

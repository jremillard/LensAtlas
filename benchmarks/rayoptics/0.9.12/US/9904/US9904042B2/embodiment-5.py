"""US9904042B2/embodiment-5: zoom lens, 12 elements, 4.45 to 206.902 mm, f/2.9 to 6.1. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d23, d25
    1: (4.45, 2.90073, 41.9908, 0.7, 38.0, 4.0137, 4.0, 6.5734, 1.178085),
    2: (30.3448, 4.76104, None, 38.0, 9.1383, 19.7354, 5.0, 2.1399, 1.209709),
    3: (206.9017, 6.09964, None, 65.1258, 1.5, 11.574, 29.4323, 2.5681, 1.124138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.60976, 1.04725e-04, 2.12223e-07, 1.45232e-08, -1.24938e-09),
    14: (0.0, 1.42668e-04, -5.82692e-08, -9.34423e-09, -1.0107e-09),
    22: (0.0, -1.44465e-04, -7.23537e-06, 1.18316e-06, -2.43212e-08),
    23: (0.0, -1.02402e-04, -1.34449e-05, 1.85128e-06, -3.97456e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.7487, 1.7, (1.8061, 33.3)),  # 1
        (50.333, 4.7456, (1.497, 81.6)),
        (-605.3968, 0.2, None),
        (46.6192, 3.4519, (1.59282, 68.6)),
        (150.1864, d5, None),  # 5
        (67.977, 1.0, (1.8042, 46.5)),
        (8.2248, 5.3215, None),
        (-17.4826, 0.7, (1.8042, 46.5)),
        (44.7636, 0.2, None),
        (23.2259, 1.8795, (1.94595, 18)),  # 10
        (-191.0307, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (10.4437, 2.8884, (1.60602, 57.4)),
        (-29.9132, 1.3748, None),
        (-487.2325, 1.4122, (1.497, 81.6)),  # 15
        (-30.8298, 0.5, (1.8061, 33.3)),
        (11.021, 0.7969, None),
        (17.9494, 2.614, (1.497, 81.6)),
        (-11.5864, d19, None),
        (-75.0218, 1.0, (1.497, 81.6)),  # 20
        (15.8085, d21, None),
        (20.0292, 2.0364, (1.5441, 56.1)),
        (-27.4543, d23, None),
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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

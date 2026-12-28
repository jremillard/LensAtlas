"""US7692872B2/example-2: zoom lens, 9 elements, 5.13 to 49.07 mm, f/3.4 to 6.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d17
    1: (5.13, 3.4, 41.89, 0.43, 15.1, 3.31, 4.38),
    2: (8.84, 4.28, 24.405, 4.3, 10.39, 7.62, 4.03),
    3: (15.82, 4.47, 13.825, 9.66, 7.34, 12.7, 3.31),
    4: (27.94, 5.66, 7.995, 13.22, 4.01, 19.12, 3.98),
    5: (49.07, 6.04, 4.57, 19.22, 1.5, 20.75, 3.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.1444e-05, 1.42313e-06, 2.33537e-08, -2.31846e-10),
    6: (0.872, -1.44875e-04, -1.9701e-06, -3.00268e-07, -2.29344e-09),
    9: (0.0, -3.46036e-04, 4.76351e-07, 8.87917e-08, -1.3235e-08),
    11: (0.0, -4.81718e-04, 6.29268e-06, 4.70679e-08, 1.43928e-07),
    12: (0.0, 6.13589e-04, 1.28943e-05, -2.53354e-08, 2.48912e-07),
    17: (0.0, 9.09058e-05, -1.56385e-06, 2.75046e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.389, 0.8, (1.92286, 18.9)),  # 1
        (18.16, 0.25, None),
        (19.779, 2.6, (1.83215, 52.64)),
        (143.273, d4, None),
        (161.987, 0.8, (1.83481, 42.71)),  # 5
        (6.905, 2.69, None),
        (-80.337, 2.04, (1.94595, 17.98)),
        (-13.334, 0.8, (1.83481, 42.71)),
        (106.434, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.845, 2.46, (1.59201, 67.02)),
        (-16.354, 0.1, None),
        (7.694, 1.51, (1.7725, 49.6)),
        (12.481, 0.8, (2.00068, 25.47)),
        (4.166, d15, None),  # 15
        (634.377, 2.66, (1.7433, 49.33)),
        (-12.596, d17, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

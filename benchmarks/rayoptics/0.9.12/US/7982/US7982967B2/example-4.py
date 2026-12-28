"""US7982967B2/example-4: zoom lens, 12 elements, 4.41 to 17.98 mm, f/2.87 to 3.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23, d25, d27
    1: (4.41, 2.87, 39.38, 0.7, 28.88, 8.13, 1.51, 3.35, 8.34, 1.005891),
    2: (8.1, 3.36, 25.57, 6.29, 14.44, 5.35, 2.4, 3.95, 12.34, 0.998492),
    3: (125.6, 5.91, 1.77, 55.29, 1.47, 1.47, 13.82, 13.75, 9.67, 1.012021),
    4: (4.91, 2.95, 38.25, -0.85, 24.29, 6.85, 1.7, 2.69, 9.55, 1.005763),
    5: (17.98, 3.91, 12.16, 27.8, 6.35, 6.54, 3.53, 7.91, 14.91, 1.011834),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.590255, -5.37746e-05, -5.67193e-07, 1.40988e-08),
    16: (-10.3304, -1.48888e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.663, 1.7, (1.8061, 33.3)),  # 1
        (44.307, 5.3, (1.497, 81.5)),
        (-613.98, 0.2, None),
        (45.199, 4.0, (1.60311, 60.6)),
        (211.633, d5, None),  # 5
        (38.681, 1.0, (1.883, 40.8)),
        (9.6, 2.8, None),
        (31.721, 0.8, (1.883, 40.8)),
        (9.518, 3.2, None),
        (-34.586, 0.7, (1.883, 40.8)),  # 10
        (434.24, 0.2, None),
        (18.107, 2.0, (1.94595, 18)),
        (122.065, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.468, 3.0, (1.58313, 59.4)),  # 15
        (-38.643, 3.95, None),
        (39.846, 0.7, (1.84666, 23.9)),
        (9.348, 0.6, None),
        (18.711, 2.0, (1.48749, 70.2)),
        (-21.472, 0.3, None),  # 20
        (0.0, d21, None),
        (-13.247, 1.0, (1.48749, 70.2)),
        (-22.6, d23, None),
        (26.314, 2.0, (1.48749, 70.2)),
        (-26.032, d25, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d27, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

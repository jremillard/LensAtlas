"""US9470904B2/example-1: zoom lens, 12 elements, 5.15 to 68.24 mm, f/3.51 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.15, 3.51, 37.65, 0.94, 17.18, 4.48, 2.14, 4.02),
    2: (8.13, 3.87, 25.88, 4.0, 10.75, 3.07, 2.84, 7.85),
    3: (68.24, 5.9, 3.24, 22.98, 1.1, 2.95, 20.06, 6.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -3.27123e-04, 6.78754e-06, -2.91559e-07),
    14: (0.0, 5.72509e-04, 1.00441e-05, -4.50912e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.006, 0.95, (1.84666, 23.9)),  # 1
        (22.725, 3.05, (1.497, 81.5)),
        (171.041, 0.2, None),
        (26.796, 2.15, (1.6516, 58.5)),
        (133.556, d5, None),  # 5
        (-94.893, 0.5, (1.883, 40.8)),
        (6.395, 2.55, None),
        (-13.387, 0.5, (1.7725, 49.6)),
        (45.843, 0.2, None),
        (15.96, 1.45, (1.94595, 18)),  # 10
        (-186.347, d11, None),
        (0.0, 1.0, None),  # 12: stop
        (6.314, 1.95, (1.59201, 67)),
        (-28.862, 1.0, None),
        (10.979, 0.46, (1.84666, 23.8)),  # 15
        (5.831, 0.85, None),
        (-14.14, 1.5, (1.48749, 70.2)),
        (-7.079, d18, None),
        (-29.363, 0.45, (1.7725, 49.6)),
        (411.426, d20, None),  # 20
        (12.864, 2.6, (1.51633, 64.1)),
        (-29.582, 0.45, (1.76182, 26.5)),
        (-73.269, d23, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.33, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

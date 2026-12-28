"""US11789247B2/example-5: zoom lens, 10 elements, 6 to 17.7 mm, f/2.88 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d20
    1: (6.0, 2.88, 47.2, 12.98, 1.75, 3.26, 5.71),
    2: (9.61, 3.55, 37.94, 5.99, 4.45, 6.55, 4.87),
    3: (17.7, 4.63, 24.03, 0.98, 8.57, 14.33, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -3.34711e-04, -5.08396e-06, -3.51487e-08, -9.41045e-09, 3.50391e-10, -6.25488e-12),
    10: (0.0, -1.34397e-04, -4.85187e-07, 7.58034e-09, -8.54485e-10, 0.0, 0.0),
    11: (0.0, 1.903e-04, -9.921e-07, 1.91128e-08, -7.82406e-10, 0.0, 0.0),
    18: (0.0, 1.53172e-04, -2.23324e-06, 5.13847e-08, -1.10708e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.713, 0.8, (1.883, 40.8)),  # 1
        (7.51, 2.52, None),
        (13.871, 0.7, (1.55332, 71.7)),
        (6.667, 4.12, None),
        (-14.591, 0.5, (1.497, 81.5)),  # 5
        (82.003, 0.1, None),
        (21.488, 1.7, (1.85478, 24.8)),
        (-205.657, d8, None),
        (0.0, 0.5, None),  # 9: stop
        (8.533, 2.67, (1.62263, 58.2)),  # 10
        (-22.928, 2.8, None),
        (-34.596, 0.4, (1.91082, 35.3)),
        (6.606, 2.88, (1.497, 81.5)),
        (-19.126, 0.15, None),
        (25.493, 1.78, (1.497, 81.5)),  # 15
        (-13.3, d16, None),
        (159.963, 0.5, (1.59201, 67)),
        (13.238, d18, None),
        (112.954, 2.39, (1.72916, 54.7)),
        (-26.473, d20, None),  # 20
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 1.2, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

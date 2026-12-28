"""US8134783B2/embodiment-4: zoom lens, 13 elements, 5.16 to 95.85 mm, f/2.85 to 5.27. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23, d25
    1: (5.16, 2.85, 36.88, 0.7, 27.76, 8.76, 1.64, 2.01, 8.01),
    2: (18.34, 3.61, 11.93, 22.07, 9.82, 4.72, 0.95, 2.24, 14.48),
    3: (95.85, 5.27, 2.32, 41.23, 3.52, 2.07, 5.02, 19.36, 9.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.179527, -1.55788e-04, -4.02659e-07, -9.9538e-08, 2.12024e-09),
    24: (3.17692, -1.15655e-04, -3.79021e-07, -2.08695e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.857, 1.8, (1.8466, 23.4)),  # 1
        (37.555, 6.12, (1.497, 81.5)),
        (-9361.344, 0.2, None),
        (37.906, 3.22, (1.61272, 58.7)),
        (80.273, d5, None),  # 5
        (47.453, 1.0, (1.883, 40.8)),
        (8.29, 3.81, None),
        (27.18, 0.8, (1.883, 40.8)),
        (16.395, 2.25, None),
        (-29.689, 0.7, (1.8061, 33.3)),  # 10
        (26.099, 0.2, None),
        (18.379, 2.4, (1.92286, 18.9)),
        (-87.594, d13, None),
        (0.0, d14, None),  # 14: stop
        (7.875, 3.2, (1.58313, 59.4)),  # 15
        (-34.469, 1.63, None),
        (116.346, 0.8, (1.76182, 26.5)),
        (8.09, 0.5, None),
        (11.124, 0.7, (2.00069, 25.5)),
        (5.663, 2.7, (1.69895, 30.1)),  # 20
        (81.297, d21, None),
        (201.701, 0.7, (1.51633, 64.1)),
        (37.807, d23, None),
        (16.564, 2.5, (1.58313, 59.4)),
        (-114.982, d25, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 2.0, None),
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

"""US11061203B2/example-10: zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d18, d23
    1: (12.35, 1.75, 41.04, 46.26, 1.35, 1.65, 11.69),
    2: (24.76, 2.8, 23.47, 24.36, 13.28, 20.45, 2.87),
    3: (49.4, 4.3, 12.28, 2.46, 35.5, 20.12, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.47811e-05, -5.544e-08, 7.77209e-11, -7.02865e-13, -1.67398e-15),
    9: (0.0, -3.42729e-06, -5.24578e-08, 1.20213e-10, -9.58136e-13, -6.66911e-18),
}  # fmt: skip


def rows(d6, d15, d18, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (174.795, 2.0, (1.83481, 42.7)),  # 1
        (21.425, 12.04, None),
        (-48.088, 1.5, (1.48749, 70.2)),
        (149.952, 0.7, None),
        (58.187, 4.98, (1.89286, 20.4)),  # 5
        (259.762, d6, None),
        (0.0, 0.7, None),  # 7: stop
        (40.966, 6.23, (1.58313, 59.4)),
        (-97.306, 4.0, None),
        (30.041, 4.73, (1.497, 81.5)),  # 10
        (-64.147, 1.4, None),
        (117.409, 0.9, (1.90366, 31.3)),
        (22.675, 1.65, None),
        (49.824, 3.0, (1.497, 81.5)),
        (-40.815, d15, None),  # 15
        (-38.456, 0.8, (1.497, 81.5)),
        (44.379, 1.88, (1.68893, 31.1)),
        (80.193, d18, None),
        (29.709, 6.08, (1.83481, 42.7)),
        (-101.5, 1.2, (1.68893, 31.1)),  # 20
        (20.465, 1.34, None),
        (27.558, 4.62, (1.497, 81.5)),
        (-44.485, d23, None),
        (-25.132, 1.0, (1.497, 81.5)),
        (-67.081, 1.5, None),  # 25
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 4.0, None),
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

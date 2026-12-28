"""US11061203B2/example-6: zoom lens, 12 elements, 12.11 to 47.24 mm, f/1.75 to 4.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.11, 1.75, 41.6, 47.41, 2.65, 3.73, 7.97),
    2: (23.53, 2.69, 24.55, 25.32, 11.76, 22.08, 2.6),
    3: (47.24, 4.09, 12.82, 3.22, 39.21, 15.0, 4.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -7.99083e-06, 1.03604e-09, 0.0, 0.0, 0.0),
    9: (1.77314, 5.12885e-06, -1.32177e-09, 7.51745e-11, -4.54528e-13, 1.11736e-15),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (170.927, 2.0, (1.83481, 42.7)),  # 1
        (20.21, 12.74, None),
        (-37.896, 1.5, (1.48749, 70.2)),
        (756.871, 0.7, None),
        (57.38, 2.57, (1.89286, 20.4)),  # 5
        (232.102, d6, None),
        (0.0, 0.92, None),  # 7: stop
        (46.046, 5.96, (1.58313, 59.4)),
        (-48.603, 0.81, None),
        (17.251, 6.08, (1.497, 81.5)),  # 10
        (140.072, 1.0, (1.51742, 52.4)),
        (15.187, 2.83, None),
        (77.238, 0.9, (1.90366, 31.3)),
        (22.829, 5.25, (1.497, 81.5)),
        (-28.874, d15, None),  # 15
        (-54.799, 0.8, (1.497, 81.5)),
        (43.84, d17, None),
        (23.876, 6.95, (1.83481, 42.7)),
        (191.056, 1.2, (1.68893, 31.1)),
        (17.365, 1.62, None),  # 20
        (23.626, 6.27, (1.497, 81.5)),
        (-60.902, d22, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 5.35, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

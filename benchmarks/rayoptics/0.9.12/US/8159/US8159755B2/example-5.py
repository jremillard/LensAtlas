"""US8159755B2/example-5: zoom lens, 7 elements, 4.8 to 23.05 mm, f/3.2 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.8, 3.2, 43.45, 15.6, 3.03, 2.78),
    2: (9.9, 4.82, None, 5.55, 8.07, 2.9),
    3: (23.05, 6.0, None, 0.15, 21.45, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.21365e-04, -6.05646e-06, 3.5095e-08),
    2: (0.0, -1.1322e-05, 1.03773e-06, -2.8448e-07),
    6: (0.0, -6.24213e-04, 5.54267e-06, -3.0074e-06),
    7: (0.0, 2.84968e-04, 3.60168e-06, -1.62987e-06),
    13: (0.0, 7.69846e-04, 1.20785e-05, 0.0),
    14: (0.0, 1.00811e-03, 9.29636e-06, 0.0),
    15: (0.0, 3.48088e-04, -4.30433e-05, 0.0),
    16: (0.0, -1.47352e-04, -2.54103e-06, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-22.816, 0.85, (1.85135, 40.1)),  # 1
        (6.982, 1.3, None),
        (11.559, 1.8, (2.0018, 19.3)),
        (41.025, d4, None),
        (0.0, 0.0, None),  # 5
        (4.671, 1.7, (1.85135, 40.1)),
        (-65.725, 0.1, None),
        (46.2, 1.4, (2.00069, 25.46)),
        (3.792, 0.4, None),
        (6.341, 1.3, (1.497, 81.54)),  # 10
        (-16.835, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-47.748, 1.5, (1.8208, 42.71)),
        (-12.377, d14, None),
        (-9.8, 0.85, (1.5254, 56)),  # 15
        (-17.47, 0.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

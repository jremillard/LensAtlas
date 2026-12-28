"""US11137583B2/example-3: zoom lens, 7 elements, 18.6 to 53.35 mm, f/3.63 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d16
    1: (18.6, 3.63, 36.29, 54.99, 6.11, 38.56),
    2: (36.0, 5.88, 20.78, 15.5, 3.82, 56.39),
    3: (53.35, 5.88, 14.36, 2.37, 2.8, 73.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.48534e-05, 7.5779e-08, -8.37993e-10, 3.58698e-12, -5.66764e-15),
    4: (-0.279824, -5.36578e-05, 8.26563e-08, -1.29623e-09, 6.02379e-12, -1.1081e-14),
    12: (0.0, -6.61953e-05, -4.14241e-07, -7.76525e-09, 1.95146e-10, -1.57027e-12),
    13: (0.0, -1.85266e-05, -4.71949e-07, -6.57076e-09, 1.76371e-10, -1.28842e-12),
}  # fmt: skip


def rows(d6, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-224.165, 1.5, (1.59349, 67)),  # 1
        (21.217, 1.01, None),
        (18.508, 2.3, (1.5311, 55.9)),
        (15.081, 11.36, None),
        (36.541, 3.03, (1.84666, 23.8)),  # 5
        (55.499, d6, None),
        (0.0, 0.11, None),  # 7: stop
        (19.754, 6.0, (1.497, 81.5)),
        (-56.443, 7.33, None),
        (-21.021, 0.55, (1.8, 29.8)),  # 10
        (-98.7, d11, None),
        (27.239, 3.0, (1.5311, 55.9)),
        (26.032, 1.77, None),
        (-80.035, 3.1, (1.48749, 70.2)),
        (-16.557, 0.1, None),  # 15
        (0.0, d16, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

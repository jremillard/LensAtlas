"""US7646547B2/example-11: zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.99 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d10, d12
    1: (6.8, 3.99, 34.015, 14.66, 7.06, 2.83),
    2: (13.73, 5.14, None, 4.74, 11.74, 2.67),
    3: (19.6, 6.0, None, 1.59, 17.23, 1.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.1316e-05, 2.72628e-07, 9.1743e-08, -1.73728e-09),
    2: (1.207, 1.95029e-04, -4.09681e-06, -3.66823e-07, 7.83972e-09),
    3: (0.0, 6.5763e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.0576e-03, -1.10415e-04, -1.71201e-05, -2.79258e-06),
    7: (0.0, -5.76651e-04, -2.39611e-05, -2.29215e-05, 4.40799e-07),
    12: (0.0, 1.21846e-03, -1.87774e-06, -2.39335e-06, 2.1972e-07),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-12.124, 0.5, (1.497, 81.54)),  # 1
        (11.109, 1.15, (1.84666, 23.78)),
        (12.23, d3, None),
        (0.0, -0.04, None),  # 4: stop
        (15.848, 1.6, (1.72916, 54.68)),  # 5
        (-20.0, 1.2, (1.497, 81.54)),
        (-4.305, 0.1, None),
        (-8.555, 1.75, (1.83481, 42.71)),
        (-9.656, 0.5, (1.76182, 26.52)),
        (-22.922, d10, None),  # 10
        (-63.929, 1.9, (1.8061, 40.92)),
        (46.967, d12, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

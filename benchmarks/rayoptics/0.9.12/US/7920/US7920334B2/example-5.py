"""US7920334B2/example-5: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.8 to 5.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18
    1: (5.15, 2.8, 38.5, 15.12029, 4.52584, 0.599713),
    2: (9.3, 3.7, None, 6.48245, 8.64726, 0.599494),
    3: (19.4, 5.92, None, 0.9018, 18.67769, 0.598749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.1324, 1.5232e-03, -1.8557e-05, 2.4979e-07, -1.3691e-09),
    6: (-1.7302, 8.1944e-04, -1.4812e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.9854, 1.2, (1.80139, 45.46)),  # 1
        (4.8951, 2.37, None),
        (9.6794, 1.85, (1.84666, 23.78)),
        (22.8417, d4, None),
        (0.0, -0.4, None),  # 5: stop
        (5.6486, 1.5, (1.76802, 49.23)),
        (-346.7867, 0.1, None),
        (5.6601, 1.5, (1.6779, 55.43)),
        (-19.1076, 0.4, (1.90366, 31.31)),
        (3.4949, 0.65, None),  # 10
        (65.9223, 1.35, (1.456, 91.2)),
        (-11.7175, d12, None),
        (14.5, 1.55, (1.51742, 52.32)),
        (-67.1976, 1.78512, None),
        (0.0, 0.25, (1.5168, 64.12)),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, d18, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

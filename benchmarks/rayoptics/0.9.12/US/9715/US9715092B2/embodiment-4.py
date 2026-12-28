"""US9715092B2/embodiment-4: zoom lens, 10 elements, 1.54 to 12.3 mm, f/1.6 to 4.5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.54, 1.6, None, 39.01, 1.5, 2.3),
    2: (2.55, 1.83, None, 21.44, 3.2, 3.38),
    3: (12.3, 4.5, 18.63, 1.5, 10.12, 22.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.00732309, -2.52328e-05, 2.49313e-07, -3.36977e-10, -5.62066e-12),
    11: (0.0, 1.64347e-04, 6.47698e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.178, 1.6, (1.788, 47.4)),  # 1
        (14.433, 7.41, None),
        (37.22, 1.0, (1.788, 47.4)),
        (8.622, 11.38, None),
        (-21.875, 0.55, (1.755, 52.3)),  # 5
        (21.735, 0.18, None),
        (19.64, 1.9, (1.95906, 17.5)),
        (163.886, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (11.916, 6.0, (1.6935, 53.2)),  # 10
        (-422.86, 2.22, None),
        (24.068, 0.4, (1.84666, 23.8)),
        (8.682, 3.45, (1.497, 81.5)),
        (-16.004, 0.15, None),
        (374.184, 1.04, (1.497, 81.5)),  # 15
        (-78.545, d16, None),
        (-90.808, 0.7, (1.7725, 49.6)),
        (30.576, d18, None),
        (16.079, 2.08, (1.497, 81.5)),
        (-33.506, 2.0, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

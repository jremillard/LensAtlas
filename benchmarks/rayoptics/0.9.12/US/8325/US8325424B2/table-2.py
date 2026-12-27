"""US8325424B2/table-2: zoom lens, 8 elements, 4.581 to 22 mm, f/3.34 to 6.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (4.5807, 3.33997, 42.9736, 0.5, 15.4856, 1.886, 5.0667, 0.519088),
    2: (9.4609, 4.26195, None, 7.9401, 7.7577, 6.9437, 3.8205, 0.463652),
    3: (21.9997, 6.23446, None, 13.0837, 1.45, 15.4487, 2.5245, 0.499921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.54547e-05, -6.85975e-07, 0.0, 0.0),
    5: (-3.14137, 2.36281e-03, -5.94676e-05, 1.73729e-06, -2.29781e-08),
    9: (-0.274176, -2.89782e-04, -1.87247e-05, 1.84381e-06, 2.49143e-07),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.84177, 0.8, (1.84666, 23.8)),  # 1
        (22.99333, 3.2, (1.72916, 54.7)),
        (-7811.049, d3, None),
        (-58.44512, 1.2, (1.85976, 40.6)),
        (5.19121, 1.6794, None),  # 5
        (8.20411, 1.7, (1.94595, 18)),
        (16.4195, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.44243, 2.5, (1.77377, 47.2)),
        (793.4287, 0.4, (1.80518, 25.5)),  # 10
        (4.01346, 0.5, None),
        (15.48439, 1.8, (1.72916, 54.7)),
        (-12.85234, d13, None),
        (121.928, 1.8, (1.58913, 61.3)),
        (-16.82223, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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

"""US8325424B2/table-8: zoom lens, 8 elements, 5.145 to 24.24 mm, f/3.42 to 5.79. RayOptics 0.9.12.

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
    1: (5.1452, 3.42188, 39.6255, 0.5, 13.7284, 2.0537, 5.5502, 0.503184),
    2: (11.1841, 4.22392, None, 6.5774, 5.1752, 5.2917, 6.1124, 0.49016),
    3: (24.24, 5.78635, None, 12.9775, 1.45, 13.8767, 2.5363, 0.486593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.282e-05, 4.77959e-08, -1.86769e-09, 1.77279e-11),
    4: (0.0, 2.189e-04, -2.69906e-06, 1.7958e-08, -8.75673e-11),
    5: (-3.91033, 2.61805e-03, -6.55634e-05, 2.01069e-06, -2.88747e-08),
    9: (-0.323663, -2.30616e-04, -5.24116e-06, 7.79597e-07, 2.49143e-07),
    14: (0.0, -3.12216e-05, 2.03557e-05, -1.20427e-06, 2.708e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.02146, 0.8, (1.84666, 23.8)),  # 1
        (22.94949, 2.9, (1.72916, 54.7)),
        (-67.14728, d3, None),
        (-29.93103, 0.9, (1.85976, 40.6)),
        (5.46456, 1.3633, None),  # 5
        (7.77602, 1.7, (1.94595, 18)),
        (15.86423, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.80894, 2.5, (1.85976, 40.6)),
        (-17.74441, 0.4, (1.84666, 23.8)),  # 10
        (4.20335, 0.6, None),
        (31.08621, 1.7, (1.883, 40.8)),
        (-13.05352, d13, None),
        (-351.7021, 1.8, (1.58913, 61.3)),
        (-13.85677, d15, None),  # 15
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

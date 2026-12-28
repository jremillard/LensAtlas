"""US9915811B2/table-39: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 24.966, 5.023, 24.042, 66.446426),
    2: (35.0, 4.6, 38.9, 15.369, 9.721, 15.855, 74.633661),
    3: (43.87, 4.6, 32.3, 7.671, 16.645, 5.816, 84.670795),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.805e-06, -3.972e-10, 7.407e-13, -2.875e-15),
    29: (0.0, -3.223e-06, 1.193e-09, -2.836e-12, 3.893e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.638, 2.41, (1.7725, 49.6)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.964, 8.69, None),
        (63.383, 1.65, (1.72916, 54.7)),
        (31.189, 9.41, None),  # 5
        (-91.673, 2.2, (1.618, 63.4)),
        (45.953, 5.16, None),
        (52.898, 8.33, (1.6134, 44.3)),
        (-134.937, d9, None),
        (57.22, 3.52, (1.58144, 40.7)),  # 10
        (185.088, 2.3, None),
        (136.444, 1.5, (1.8, 29.9)),
        (28.661, 6.67, (1.59551, 39.2)),
        (-171.854, 6.401, None),
        (72.184, 3.83, (1.497, 81.6)),  # 15
        (-115.495, 1.57, None),
        (0.0, d17, None),  # 17: stop
        (-91.231, 1.5, (1.816, 46.6)),
        (35.11, 4.54, (1.65412, 39.7)),
        (-71.436, 1.04, None),  # 20
        (-155.405, 1.5, (1.834, 37.2)),
        (71.692, 0.94, None),
        (66.334, 2.68, (1.80518, 25.4)),
        (418.671, d24, None),
        (34.105, 5.65, (1.8061, 40.9)),  # 25
        (0.0, 1.5, (1.83481, 42.7)),
        (21.976, 11.61, (1.497, 81.6)),
        (-55.278, 0.96, None),
        (-3249.477, 0.2, (1.52972, 42.7)),
        (-3249.477, 1.76, (1.834, 37.2)),  # 30
        (35.047, 7.41, (1.48749, 70.2)),
        (-100.056, d32, None),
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

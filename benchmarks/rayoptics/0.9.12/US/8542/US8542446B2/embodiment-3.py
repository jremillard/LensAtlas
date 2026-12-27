"""US8542446B2/embodiment-3: zoom lens, 14 elements, 4.45 to 73.303 mm, f/3.44 to 6.16. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4501, 3.44164, 41.5033, 0.3, 18.5099, 3.619, 2.1738, 0.491317),
    2: (18.0934, 4.20219, None, 12.2557, 5.2649, 11.3314, 2.0894, 0.52222),
    3: (73.3027, 6.16157, None, 24.486, 0.3, 12.4827, 8.4551, 0.458123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -7.1579e-04, 3.34579e-05, -6.64896e-07, 4.88846e-09, 0.0),
    8: (0.0, -9.90606e-04, -3.67284e-06, 1.95498e-06, -6.58573e-08, 0.0),
    13: (0.0, -6.16082e-04, -3.68104e-07, -5.75983e-06, 5.43157e-07, -2.72234e-08),
    14: (0.0, 1.7834e-05, -3.72044e-06, -4.60879e-06, 4.06332e-07, -2.11784e-08),
    24: (0.0, -1.08567e-03, 1.14745e-04, -6.05001e-06, 1.55891e-07, -2.89195e-09),
    25: (0.0, -1.36541e-03, 1.09701e-04, -4.19438e-06, 2.41875e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.544, 0.75, (1.84666, 23.8)),  # 1
        (32.901, 0.01, (1.56732, 42.8)),
        (32.901, 2.6109, (1.497, 81.6)),
        (-118.2034, 0.15, None),
        (24.2185, 1.5259, (1.72916, 54.7)),  # 5
        (50.9768, d6, None),
        (29.359, 0.5, (1.87702, 37)),
        (5.2996, 4.053, None),
        (-7.8908, 0.3, (1.72916, 54.7)),
        (-60.1367, 0.2368, None),  # 10
        (41.5272, 1.2755, (1.94595, 18)),
        (-26.558, d12, None),
        (6.0696, 2.3711, (1.58332, 59.1)),
        (-23.8815, 0.3189, None),
        (7.1432, 1.3884, (1.497, 81.6)),  # 15
        (109.6119, 0.01, (1.56732, 42.8)),
        (109.6119, 0.3, (1.90366, 31.3)),
        (4.9543, 0.458, None),
        (23.144, 1.098, (1.52996, 55.8)),
        (-12.3013, 0.4, None),  # 20
        (0.0, d21, None),  # 21: stop
        (30.2047, 0.5, (1.883, 40.8)),
        (10.2695, d23, None),
        (10.6643, 2.0427, (1.52996, 55.8)),
        (-98.2282, 2.8434, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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

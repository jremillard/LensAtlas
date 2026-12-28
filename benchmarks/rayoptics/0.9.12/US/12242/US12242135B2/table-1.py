"""US12242135B2/table-1: camera lens, 6 elements, 10.238 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 10.238 / 1.65
HALF_FIELD = 28.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.92, 1.55, (1.776, 49.6)),  # 1
    (22.51, 1.902, None),
    (-13.228, 0.6, (1.582, 41.5)),
    (6.264, 3.693, None),
    (12.284, 4.73, (1.888, 40.8)),  # 5
    (-20.663, 0.1, None),
    (0.0, 0.76, None),  # 7: stop
    (9.489, 3.515, (1.707, 48.8)),
    (-6.589, 1.147, (1.813, 24.1)),
    (21.003, 4.187, None),  # 10
    (49.705, 3.5, (1.579, 62)),
    (6433.696, 0.52, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.562, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.435, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.5442806, 2.165512e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-1.567027, 5.90281e-04, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -1.948717e-03, -1.404632e-04, 1.190215e-05, -1.106931e-06, 2.610738e-08),
    12: (0.0, -8.032534e-04, -1.053855e-04, 2.275369e-06, 4.361826e-09, -3.299868e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

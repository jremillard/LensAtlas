"""US12242135B2/table-9: camera lens, 6 elements, 10.603 mm, f/1.7998. RayOptics 0.9.12.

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
EPD = 10.603 / 1.7998
HALF_FIELD = 28.665

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0, 2.669, (1.776, 49.6)),  # 1
    (16.155, 1.139, None),
    (-20.453, 0.75, (1.593, 42.8)),
    (6.0, 3.94, None),
    (0.0, 0.625, None),  # 5: stop
    (12.275, 1.676, (1.823, 43)),
    (-29.631, 1.733, None),
    (10.154, 3.788, (1.751, 46.2)),
    (-6.338, 0.75, (1.792, 24.2)),
    (22.46, 4.33, None),  # 10
    (18.087, 2.45, (1.585, 61)),
    (29.05, 0.52, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.562, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 1.178, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (9.86586, 2.79998e-04, 1.76888e-07, 1.16564e-07, 0.0, 0.0),
    4: (-1.1536, 5.30376e-04, -1.39688e-06, 1.37576e-07, 0.0, 0.0),
    11: (0.0, -2.77754e-03, -1.44029e-04, -9.73554e-07, 4.92115e-07, -7.3214e-08),
    12: (16.8552, -2.30918e-03, -1.18256e-04, 3.79047e-06, -1.0365e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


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

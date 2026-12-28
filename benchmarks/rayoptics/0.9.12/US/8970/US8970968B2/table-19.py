"""US8970968B2/table-19: camera lens, 8 elements, 8.5 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 8.5 / 1.9
HALF_FIELD = 30.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (104.823, 0.8, (1.6516, 58.4)),  # 1
    (6.09, 3.259, None),
    (-17.678, 0.8, (1.59551, 39.2)),
    (8.839, 2.591, (1.883, 40.8)),
    (-23.146, 0.1, None),  # 5
    (9.315, 2.577, (1.8042, 46.5)),
    (-14.474, 0.8, (1.62004, 36.3)),
    (95.055, 1.552, None),
    (0.0, 1.8, None),  # 9: stop
    (-8.124, 0.8, (1.76182, 26.6)),  # 10
    (6.147, 3.097, (1.6516, 58.4)),
    (-14.373, 1.271, None),
    (17.877, 2.017, (1.883, 40.8)),
    (-23.315, 5.837, None),
    (0.0, 0.55, (1.5168, 64.2)),  # 15
    (0.0, 0.62, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.529305, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.232e-04, 1.714e-05, 2.565e-08),
    13: (0.0, -2.522e-04, 2.475e-06, 6.534e-08),
    14: (0.0, -1.42e-04, -3.601e-06, 1.56e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9247134B2/example-3: camera lens, 8 elements, 23 mm, f/2.03. RayOptics 0.9.12.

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
EPD = 23 / 2.03
HALF_FIELD = 31.691

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.32, 1.5, (1.48749, 70.45)),  # 1
    (10.412, 10.088, None),
    (-13.114, 5.869, (1.83481, 42.72)),
    (-16.747, 0.2, None),
    (30.498, 4.839, (1.8042, 46.49)),  # 5
    (-20.871, 0.8, (1.84666, 23.78)),
    (-49.28, 0.8, None),
    (0.0, 3.001, None),  # 8: stop
    (-66.253, 0.8, (1.6968, 55.48)),
    (21.95, 5.225, None),  # 10
    (17.603, 5.412, (1.58313, 59.38)),
    (-21.633, 0.2, None),
    (33.186, 0.8, (1.64769, 33.84)),
    (10.836, 3.449, (1.497, 81.61)),
    (18.319, 19.017, None),  # 15
    (0.0, 3.0, (1.5168, 64.2)),
    (0.0, 1.002879, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -4.1011e-05, 2.70047e-08, 0.0),
    12: (0.0, 3.20724e-05, 1.97597e-09, 3.58643e-10),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12535661B2/example-4: camera lens, 8 elements, 12.771 mm, f/1.3. RayOptics 0.9.12.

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
EPD = 12.771 / 1.3
HALF_FIELD = 32.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-18.944, 0.6, (1.56732, 42.8)),  # 1
    (64.073, 0.1, None),
    (10.234, 1.24, (2.001, 29.1)),
    (15.665, 2.72, None),
    (0.0, -0.91, None),  # 5: stop
    (13.321, 2.38, (1.85135, 40.1)),
    (-38.3, 0.1, None),
    (33.773, 2.53, (1.72916, 54.7)),
    (-10.143, 0.36, (1.89286, 20.4)),
    (14.0, 1.36, None),  # 10
    (-68.406, 0.43, (1.51742, 52.4)),
    (12.849, 3.35, (1.95375, 32.3)),
    (-20.435, 4.12, None),
    (72.982, 1.2, (1.5311, 55.9)),
    (9.258, 1.12, None),  # 15
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.62447e-04, -5.91901e-07, 4.11336e-08, 0.0, 0.0),
    7: (0.0, 1.05526e-04, 1.2047e-07, 3.93658e-08, 0.0, 0.0),
    14: (0.0, -3.92508e-03, 8.56282e-05, -6.61534e-07, -4.48628e-09, 0.0),
    15: (0.0, -3.19957e-03, 7.24731e-05, -1.35769e-06, 1.87146e-08, -1.3039e-10),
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

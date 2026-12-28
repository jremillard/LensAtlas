"""US9739985B2/example-4: wide-angle lens, 11 elements, 8.15 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.15 / 2.19
HALF_FIELD = 54.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1446.268, 4.5, (1.491, 57.58)),  # 1: stop
    (46.489, 32.1, None),
    (-402.695, 2.5, (1.68893, 31.07)),
    (22.616, 12.13, None),
    (-46.728, 2.01, (1.63854, 55.38)),  # 5
    (38.673, 12.0, (1.62004, 36.26)),
    (-50.526, 45.8, None),
    (30.715, 4.19, (1.84666, 23.78)),
    (-59.607, 0.75, None),
    (-34.061, 1.2, (1.83481, 42.73)),  # 10
    (35.258, 2.47, None),
    (22.215, 10.7, (1.51742, 52.43)),
    (-20.645, 0.25, (1.52516, 53.74)),
    (-20.645, 4.07, None),
    (-26.387, 1.51, (1.84666, 23.78)),  # 15
    (17.957, 12.56, (1.497, 81.54)),
    (-28.714, 0.2, None),
    (33.412, 8.61, (1.48749, 70.23)),
    (-54.179, 12.05, None),
    (0.0, 26.3, (1.5168, 64.2)),  # 20
    (0.0, -0.0604, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-784472.13, 5.0285803e-04, -1.4433391e-05, -2.6410952e-07, 3.1997209e-08, -1.3128049e-09, 5.5924347e-11, -2.1997314e-12, 6.1740194e-14, -1.1860878e-15, 1.4932789e-17, -9.217884e-20, -3.655482e-22, 1.0262388e-23, -5.0941991e-26),
    2: (-0.45285529, 5.7909912e-04, -3.1321963e-05, 1.4510267e-06, -6.2920446e-08, 1.0277511e-09, -1.515555e-12, 2.4293178e-12, -1.0773698e-13, 1.4209462e-16, 3.8261978e-17, 2.0718695e-19, -2.0437031e-20, 1.9521064e-22, -2.4341327e-25),
    14: (-0.3774539, -1.8262067e-05, 3.0902955e-05, -6.1428217e-07, -1.6935439e-06, 8.4898847e-07, -1.9666026e-07, 2.6484703e-08, -2.2684104e-09, 1.4282048e-10, -8.6986473e-12, 5.0846322e-13, -1.7859718e-14, 1.1108696e-16, 6.8961665e-18),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

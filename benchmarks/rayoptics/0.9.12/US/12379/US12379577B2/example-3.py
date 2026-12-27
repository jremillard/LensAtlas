"""US12379577B2/example-3: miniature camera lens, 7 elements, 6.72 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.72 / 1.9
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3731, None),  # 1: stop
    (2.9839, 0.5648, (1.535, 55.69)),
    (3.731, 0.2154, None),
    (2.9517, 0.8145, (1.535, 55.69)),
    (47.6558, 0.0419, None),  # 5
    (95.9674, 0.3305, (1.661, 20.37)),
    (6.0218, 0.5391, None),
    (22.7066, 0.5143, (1.671, 19.24)),
    (90.6004, 0.7951, None),
    (-6.1998, 0.5902, (1.535, 55.69)),  # 10
    (-3.4503, 0.069, None),
    (3.7088, 0.54, (1.639, 23.52)),
    (3.3811, 0.9049, None),
    (-8.2178, 0.65, (1.535, 55.69)),
    (5.6595, 0.149, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.87, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.849923, -6.265716e-03, 1.16195e-02, -2.216782e-02, 2.173114e-02, -1.322498e-02, 5.025954e-03, -1.16045e-03, 1.493802e-04, -8.283309e-06),
    3: (-7.382718, -1.613661e-02, 4.284868e-04, 1.392261e-03, -4.568241e-03, 5.711455e-03, -3.355517e-03, 1.041653e-03, -1.662146e-04, 1.068937e-05),
    4: (-2.769605, -1.210591e-02, 1.410604e-02, -2.266321e-02, 2.47683e-02, -1.571826e-02, 6.448059e-03, -1.701799e-03, 2.616943e-04, -1.773496e-05),
    5: (0.0, -4.711808e-02, 3.16298e-02, 8.317084e-03, -3.727876e-02, 3.560212e-02, -1.843363e-02, 5.562373e-03, -9.101134e-04, 6.195571e-05),
    6: (0.0, -3.412235e-02, 3.773663e-02, 1.169499e-02, -5.750636e-02, 6.005424e-02, -3.445125e-02, 1.170987e-02, -2.197249e-03, 1.75221e-04),
    7: (5.302558, 6.569761e-04, 8.238525e-03, 1.785887e-02, -4.631869e-02, 4.863709e-02, -2.928785e-02, 1.047621e-02, -2.056836e-03, 1.707859e-04),
    8: (0.0, -2.818239e-02, 1.776851e-03, -6.630992e-03, 1.591351e-02, -2.050048e-02, 1.457763e-02, -5.884827e-03, 1.266834e-03, -1.124974e-04),
    9: (0.0, -2.866583e-02, 1.468099e-02, -3.096984e-02, 3.418907e-02, -2.337439e-02, 1.00198e-02, -2.621007e-03, 3.827866e-04, -2.379313e-05),
    10: (3.220087, 4.043124e-02, -2.67344e-02, 1.741816e-02, -1.276945e-02, 6.621744e-03, -2.279128e-03, 4.779203e-04, -5.426921e-05, 2.558595e-06),
    11: (-1.186055, 2.683855e-02, -1.784698e-02, 8.189987e-03, -2.927903e-03, 9.35495e-04, -3.212726e-04, 7.580613e-05, -9.000961e-06, 4.077806e-07),
    12: (-1.964948, -3.199149e-02, -1.399394e-02, 5.985822e-03, -3.741686e-04, -1.423859e-04, -1.24805e-05, 1.250464e-05, -1.691651e-06, 7.067409e-08),
    13: (-2.448687, -2.801804e-02, -1.184192e-02, 5.774134e-03, -8.689256e-04, -1.022614e-05, 1.871132e-05, -2.314535e-06, 1.203512e-07, -2.371347e-09),
    14: (-4.979628, -2.88841e-02, -8.223544e-03, 5.287288e-03, -1.095308e-03, 1.259591e-04, -8.848598e-06, 3.783385e-07, -9.066499e-09, 9.35279e-11),
    15: (0.0, -3.710406e-02, 4.639806e-04, 2.016323e-03, -5.522028e-04, 7.389665e-05, -5.717389e-06, 2.592005e-07, -6.391688e-09, 6.620258e-11),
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

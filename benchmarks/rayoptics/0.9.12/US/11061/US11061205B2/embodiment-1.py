"""US11061205B2/embodiment-1: miniature camera lens, 6 elements, 4.275 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.275 / 1.9
HALF_FIELD = 39.405

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.307, None),  # 1: stop
    (1.948, 0.426, (1.683, 69.538)),
    (3.124, 0.114, None),
    (6.18, 0.487, (1.581, 70)),
    (22.737, 0.038, None),  # 5
    (6.945, 0.472, (1.766, 27.305)),
    (3.072, 0.205, None),
    (8.119, 0.387, (1.633, 70.001)),
    (-11.529, 0.447, None),
    (-3.717, 0.337, (1.705, 40)),  # 10
    (-7.611, 0.263, None),
    (1.274, 0.791, (1.55, 41.239)),
    (1.23, 0.608, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.604, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15198, -1.2438639e-02, 6.19334e-03, -1.2856191e-02, 1.4513705e-02, -9.721389e-03, 3.966559e-03, -1.082812e-03),
    3: (3.3582, -2.3346291e-02, -4.6723045e-02, 3.9482015e-02, 6.56162e-03, -1.2953172e-02, 3.392484e-03, -1.666146e-03),
    4: (7.4151, 2.2110692e-02, -3.5197972e-02, 6.313123e-03, 4.3748591e-02, -2.4095196e-02, -9.7619e-04, -1.01811e-05),
    5: (-1651.7, -1.7223667e-02, 1.4529808e-02, -1.260806e-01, 7.494245e-02, 1.4833866e-02, -1.4809209e-02, 2.06949e-04),
    6: (16.229, -1.0866597e-01, 4.623632e-03, -3.7988987e-02, -3.25212e-02, 8.6477361e-02, -3.1248055e-02, 2.72991e-04),
    7: (-17.495, -7.977781e-03, 3.5854214e-02, -1.3356883e-01, 1.9477568e-01, -1.2972297e-01, 3.2881709e-02, 6.90555e-04),
    8: (-55.619, -2.3616411e-02, -5.286859e-03, 6.8318291e-02, -6.1528172e-02, -2.847024e-03, 2.6789284e-02, -1.0332606e-02),
    9: (56.092, -1.6751217e-02, -7.4591933e-02, 1.2757561e-01, -9.7363633e-02, 4.1642631e-02, -7.29754e-03, -1.60761e-04),
    10: (-29.918, 1.0060352e-01, -2.9315569e-01, 3.951076e-01, -4.3810539e-01, 3.0500029e-01, -1.1607969e-01, 1.8014357e-02),
    11: (10.153, -1.1121307e-01, 2.0777711e-01, -2.625787e-01, 1.746405e-01, -6.5168383e-02, 1.27e-02, -9.8e-04),
    12: (-7.2837, -1.1121307e-01, 2.9253896e-02, -3.47372e-03, 4.12644e-05, 4.61e-05, 2.64e-06, -1.04e-06),
    13: (-4.7998, -1.2721092e-01, 1.7755769e-02, -2.728024e-03, 1.79374e-04, 2.31e-06, -7.35e-07, 1.49e-08),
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

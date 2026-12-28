"""US10274699B1/embodiment-1: miniature camera lens, 6 elements, 4.274 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.274 / 2
HALF_FIELD = 39.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.793, None),  # 1: stop
    (2.539, 0.605, (1.5297, 64.15)),
    (3.476, 0.087, None),
    (2.341, 0.405, (1.706466, 70)),
    (4.153, 0.348, None),  # 5
    (-42.369, 0.381, (1.657616, 26.25)),
    (-41.412, 0.16, None),
    (-2.709, 0.756, (1.512826, 70)),
    (-1.672, 0.114, None),
    (-4.718, 0.381, (1.625325, 25)),  # 10
    (-6.4, 0.271, None),
    (2.15, 0.733, (1.708435, 33.95)),
    (1.306, 0.645, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.619, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11479, -1.7223086e-02, 6.994325e-03, -1.809893e-02, 1.3911086e-02, -6.874704e-03, 1.683491e-03, -4.65e-06),
    3: (-5.8335, -9.1614204e-02, 2.7337444e-02, 1.4853619e-02, -4.290784e-03, -1.4350451e-02, 1.1516066e-02, 1.18878e-04),
    4: (-5.4889, -9.843309e-03, -2.1147207e-02, 2.0014255e-02, 4.5476663e-02, -7.2264711e-02, 3.8089888e-02, -4.0023e-05),
    5: (12.462, -4.8447741e-02, -5.4474097e-02, -2.8296896e-02, 6.9105526e-02, -7.71035e-02, 3.5273354e-02, -2.231179e-03),
    6: (1345.9, -7.7768049e-02, -5.4258119e-02, -7.565298e-02, -1.0825169e-02, 3.3784708e-02, 3.914625e-03, 1.932713e-03),
    7: (-1101.9, -2.8626384e-02, 6.4781225e-02, -1.5871102e-01, 1.691923e-01, -9.5070907e-02, 2.0199362e-02, -6.60238e-05),
    8: (2.4181, 1.4914821e-02, 6.0375589e-02, 6.6231188e-02, -6.2407288e-02, -1.3036783e-02, 2.41e-02, -5.68e-03),
    9: (-0.26229, -8.3933e-04, -7.6026208e-02, 1.2992423e-01, -1.0050355e-01, 4.0091588e-02, -4.97e-03, 5.66e-06),
    10: (-20.092, 7.5977411e-02, -2.2244929e-01, 3.7503873e-01, -4.514053e-01, 3.09e-01, -1.11e-01, 1.61e-02),
    11: (-15.165, -1.0224782e-01, 2.2229786e-01, -2.7143102e-01, 1.76e-01, -6.47e-02, 1.26e-02, -1.01e-03),
    12: (-30.201, -1.0224782e-01, 3.3224321e-02, -2.35742e-03, -2.10897e-04, 1.91429e-05, 7.36e-06, -1.19e-06),
    13: (-8.1027, -1.366457e-01, 1.7909081e-02, -3.249706e-03, 3.39e-04, -1.86e-05, 3.84e-07, -2.19e-09),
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

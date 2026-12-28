"""US11435556B2/table-5: miniature camera lens, 6 elements, 6.445 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 6.445 / 2.6
HALF_FIELD = 22.555

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.557, None),  # 1: stop
    (1.52, 0.584, (1.497, 81.61)),
    (8.425, 0.073, None),
    (4.693, 0.595, (1.5444, 55.82)),
    (7.256, 0.125, None),  # 5
    (-22.066, 0.23, (1.661, 20.53)),
    (6.196, 0.353, None),
    (608.436, 0.23, (1.5444, 55.82)),
    (3.026, 0.551, None),
    (18.717, 0.324, (1.661, 20.53)),  # 10
    (-12.727, 1.33, None),
    (-2.834, 0.573, (1.5346, 55.69)),
    (-9.399, 0.392, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.5589, -1.971e-03, 1.3e-02, -1.3777e-02, 1.413e-02, 3.3771e-04, -2.1023e-03, -6.7396e-04),
    3: (-22.736, 1.3278e-02, 6.6551e-02, 2.5837e-02, 1.6685e-03, -1.134e-02, -1.8721e-02, 8.9448e-03),
    4: (7.0944, 2.7108e-02, 8.7334e-02, 2.8573e-02, -2.0355e-02, -1.7339e-02, 3.9062e-03, 1.6154e-03),
    5: (2.0753, -3.7846e-02, -5.2689e-03, 2.6995e-02, -5.7629e-03, -2.9949e-02, 1.8516e-02, 9.7306e-05),
    6: (78.52, -5.0017e-02, 1.3246e-01, -5.4306e-02, -1.728e-02, 8.6862e-02, -1.1775e-01, 5.7268e-02),
    7: (-367.05, 1.1815e-01, -6.3036e-02, 2.9416e-01, 1.4533e-01, -1.016e+00, 1.5316e+00, -7.5827e-01),
    8: (9.9331, -4.0528e-01, 2.8528e-01, 2.9508e-01, -9.5884e-01, 2.929e-02, 1.904e+00, -1.7904e+00),
    9: (-53.733, -1.3805e-01, 1.3709e-01, -2.7432e-03, -2.4657e-02, -1.7144e-02, -6.586e-02, 5.6152e-02),
    10: (89.275, -6.8248e-02, -4.9829e-03, 2.9176e-02, -2.7476e-03, -3.3638e-03, -3.5398e-04, 3.4815e-04),
    11: (-31.771, -4.7467e-02, -1.635e-03, 8.5328e-03, 2.7887e-03, -4.0351e-04, -5.2067e-04, 4.6959e-05),
    12: (-0.1362, -6.3523e-02, 2.9653e-02, -4.9816e-03, -3.7896e-04, 3.8551e-04, -4.7806e-05, 3.5557e-07),
    13: (-6.5245, -1.1238e-01, 4.244e-02, -1.0477e-02, 9.8683e-04, 2.2409e-04, -8.4391e-05, 8.2162e-06),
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

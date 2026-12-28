"""US11402613B2/embodiment-1: miniature camera lens, 6 elements, 3.397 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.397 / 2.8
HALF_FIELD = 43.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.505, 0.469, (1.5439, 55.95)),
    (8.427, 0.114, None),
    (-37.399, 0.344, (1.5439, 55.95)),
    (-7.313, 0.19, None),  # 5
    (-2.482, 0.338, (1.5672, 37.49)),
    (-1.138, 0.081, None),
    (-1.688, 0.291, (1.6713, 19.24)),
    (3.726, 0.13, None),
    (3.314, 0.764, (1.6713, 19.24)),  # 10
    (-3.21, 0.181, None),
    (10.007, 0.551, (1.5843, 28.25)),
    (1.398, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.38, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.81975, -6.8183e-02, 1.7697e-01, -1.2436e+00, 2.0849e+00, -4.5942e-01, 6.2028e-01, -3.1551e+00, 0.0, 0.0),
    3: (0.0, -1.0889e-01, 3.7325e-02, -1.5669e+00, 3.3346e+00, 7.9496e-02, 1.2094e+00, 7.3228e-04, 0.0, 0.0),
    4: (0.0, -1.1193e-01, 1.7313e-02, -1.7978e+00, 3.5643e+00, 1.4867e+00, -5.6133e-01, 1.6763e-03, 0.0, 0.0),
    5: (0.0, -4.771e-02, -2.0955e-01, 3.6475e-01, -1.1472e+00, -7.1316e-01, 2.8682e-01, 3.8316e+00, 0.0, 0.0),
    6: (0.37008, -1.0969e-01, 1.5069e-01, -1.8467e-01, 6.0952e-02, -7.7552e-01, -1.6149e+00, -1.0726e+00, 0.0, 0.0),
    7: (-5.0103, -9.9076e-02, -5.9425e-03, 1.7691e-02, 3.3922e-02, -2.8413e-01, -2.3551e-01, 2.2125e-01, 0.0, 0.0),
    8: (-13.647, -1.201e-01, 8.3428e-02, -9.8046e-01, 1.6872e+00, -2.4765e+00, 2.3313e+00, -6.9524e-01, 0.0, 0.0),
    9: (0.0, -6.1997e-02, -4.6101e-01, 8.1027e-01, -6.1382e-01, -2.2317e-01, 5.1697e-01, -1.6839e-01, 0.0, 0.0),
    10: (0.0, 4.971e-02, -2.91e-01, -1.5251e-01, 1.1695e+00, -1.6272e+00, 9.1207e-01, -1.8141e-01, 0.0, 0.0),
    11: (-5.544, 2.0808e-01, 4.3709e-01, 4.3621e-01, -2.406e-01, 7.4497e-02, -1.2052e-02, 7.8759e-04, 0.0, 0.0),
    12: (11.319, -1.37e-01, -2.1679e-01, 2.9123e-01, -1.2141e-01, 7.9644e-03, 9.899e-03, -3.5345e-03, 4.909e-04, -2.5482e-05),
    13: (-2.9248, -2.5357e-01, 2.0141e-01, -1.3571e-01, 7.1227e-02, -2.5905e-02, 6.0328e-03, -8.4739e-04, 6.4919e-05, -2.0695e-06),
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

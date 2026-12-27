"""US12124005B2/example-7: miniature camera lens, 5 elements, 6.17 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.17 / 2.4
HALF_FIELD = 20.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.697, None),  # 1: stop
    (1.4807, 0.9342, (1.544, 56.44)),
    (13.4965, 0.187, None),
    (3.7151, 0.205, (1.671, 19.24)),
    (1.7826, 0.2992, None),  # 5
    (5.6522, 0.222, (1.535, 55.69)),
    (3.971, 1.5733, None),
    (-3.4172, 0.25, (1.544, 56.44)),
    (26.0682, 0.1632, None),
    (-11.6629, 0.656, (1.671, 19.24)),  # 10
    (-5.4731, 0.2834, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3677, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.006268441, -2.363215e-03, -2.213605e-02, 1.16223e-01, -3.868515e-01, 7.119788e-01, -7.373618e-01, 4.304463e-01, -1.317356e-01, 1.628408e-02),
    3: (0.0, -6.600476e-02, 2.185304e-01, -6.96604e-01, 2.353081e+00, -4.742227e+00, 5.491443e+00, -3.670779e+00, 1.322534e+00, -1.99288e-01),
    4: (5.549858, -3.014992e-01, 7.79375e-01, -1.648895e+00, 6.485916e+00, -1.905059e+01, 3.167053e+01, -2.989168e+01, 1.509936e+01, -3.179211e+00),
    5: (2.350703, -3.501675e-01, 1.094514e+00, -3.578203e+00, 1.722686e+01, -5.534939e+01, 1.03112e+02, -1.103154e+02, 6.235532e+01, -1.398134e+01),
    6: (6.097408, -1.053709e-02, 3.477844e-01, -3.574272e-01, 4.81067e+00, -3.183513e+01, 1.012744e+02, -1.731941e+02, 1.533887e+02, -5.518828e+01),
    7: (3.04042, 9.184195e-02, 3.840731e-01, -2.423122e+00, 1.874796e+01, -8.882694e+01, 2.522336e+02, -4.215224e+02, 3.818238e+02, -1.443346e+02),
    8: (3.145283, -1.228625e-01, -9.591628e-02, 6.326247e-02, 6.179794e-01, -1.48751e+00, 1.531743e+00, -8.270083e-01, 2.304152e-01, -2.623522e-02),
    9: (0.0, -1.70203e-02, -4.326065e-01, 7.262735e-01, -4.953021e-01, 2.932299e-02, 1.547638e-01, -9.159961e-02, 2.170119e-02, -1.917541e-03),
    10: (31.0, 7.415417e-02, -3.075162e-01, 4.617728e-01, -3.570687e-01, 1.390269e-01, -1.917902e-02, -3.595994e-03, 1.467942e-03, -1.321233e-04),
    11: (-0.9189326, -2.034423e-02, -7.016865e-02, 1.445714e-01, -1.516224e-01, 9.914171e-02, -4.184919e-02, 1.095914e-02, -1.599506e-03, 9.866031e-05),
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

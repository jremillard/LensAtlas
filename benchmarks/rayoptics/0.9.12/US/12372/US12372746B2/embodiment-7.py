"""US12372746B2/embodiment-7: wide-angle lens, 5 elements, 2.22 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.22 / 2.4
HALF_FIELD = 52.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1
    (1.5528, 0.231, (1.544, 56)),
    (3.4106, 0.05, None),
    (0.0, 0.147, None),  # 4: stop
    (22.5786, 0.316, (1.534, 56)),  # 5
    (-2.1893, 0.275, None),
    (-0.8511, 0.168, (1.68, 18.2)),
    (-1.3409, -0.155, None),
    (0.0, 0.195, None),
    (-35.5385, 0.299, (1.566, 37.4)),  # 10
    (-8.114, 0.201, None),
    (0.6659, 0.418, (1.639, 23.5)),
    (0.6248, 0.466, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.352, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (2.47252, -2.89708948e-01, 8.34789612e-01, -1.13779106e+01, 5.0222432e+01, -1.18868772e+02, 1.05389395e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (10.1216, -2.38233343e-01, -1.31169023e+00, 6.38221982e+00, -3.67581709e+01, 9.64712268e+01, -9.62194604e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-29.6904, -2.63504829e-01, -1.5804633e+00, 5.48964942e+00, -2.66446004e+01, 2.00160101e+01, 3.78039274e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (6.22277, -3.13187053e-01, -6.93678749e-01, -7.15974456e-01, 2.00946013e+00, -4.42753468e+00, 5.0269432e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.764434, -6.71569963e-01, -1.97558431e+00, 1.85096612e+01, -1.38922666e+02, 7.52059633e+02, -2.0808383e+03, 2.79255286e+03, -1.46655789e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.09523, 1.41621063e+00, -1.82136144e+01, 8.99171669e+01, -3.05958406e+02, 7.67493327e+02, -1.2947601e+03, 1.33692012e+03, -7.51564744e+02, 1.74680109e+02, 0.0, 0.0, 0.0, 0.0),
    10: (-90.0, 2.73052969e+00, -1.61022172e+01, 6.60732246e+01, -1.99667756e+02, 4.32061607e+02, -6.5731863e+02, 6.92178517e+02, -4.91934214e+02, 2.24478234e+02, -5.92096333e+01, 6.8457827e+00, 0.0, 0.0),
    11: (-89.4645, -1.16125231e+00, 1.37044789e+01, -5.78369637e+01, 1.45282195e+02, -2.51527361e+02, 3.22161165e+02, -3.17196307e+02, 2.42817801e+02, -1.42279526e+02, 6.12299669e+01, -1.80467654e+01, 3.22382468e+00, -2.61395441e-01),
    12: (-4.11812, -6.55307442e-01, 1.73330513e+00, -4.02833854e+00, 7.12510087e+00, -9.82394158e+00, 1.02747512e+01, -7.80906193e+00, 4.15993422e+00, -1.49780274e+00, 3.45341379e-01, -4.58892154e-02, 2.66829563e-03, 0.0),
    13: (-2.45209, -7.59061968e-01, 1.69172338e+00, -2.83219888e+00, 3.36574642e+00, -2.87169242e+00, 1.7825317e+00, -8.10367957e-01, 2.69462291e-01, -6.48142245e-02, 1.09958207e-02, -1.25115114e-03, 8.59504876e-05, -2.70239358e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10, 5: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

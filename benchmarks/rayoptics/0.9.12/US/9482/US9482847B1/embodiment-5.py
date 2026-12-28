"""US9482847B1/embodiment-5: miniature camera lens, 6 elements, 4.581 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.581 / 1.6
HALF_FIELD = 40.0102

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.081, None),  # 1: stop
    (3.499376378, 0.444, (1.565, 58)),
    (4.757120049, 0.168, None),
    (2.623658293, 0.382, (1.565, 58)),
    (4.389772121, 0.745, None),  # 5
    (-2.564491183, 0.2, (1.65, 21.4)),
    (-7.158178111, 0.109, None),
    (5.473933456, 2.037, (1.565, 58)),
    (-5.489489464, 0.552, None),
    (4.901329793, 0.6, (1.565, 58)),  # 10
    (-2.2449013, 0.387, None),
    (-6.445227323, 0.329, (1.565, 54.5)),
    (1.584949414, 0.8, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.113506, 2.484823e-02, 1.785829e-03, -2.121721e-03, 9.888503e-04, 0.0, 0.0),
    3: (-47.61575, -1.352229e-02, 1.017461e-02, -4.104217e-03, 1.292678e-03, 0.0, 0.0),
    4: (-10.08016, -2.715606e-02, -1.057994e-02, 1.706788e-03, 1.05359e-04, 0.0, 0.0),
    5: (-1.779355, -4.099484e-02, -1.426677e-02, 3.130747e-03, -1.899803e-04, 0.0, 0.0),
    6: (1.374078, 2.918247e-02, -1.140996e-02, 3.955878e-04, 6.913888e-04, 0.0, 0.0),
    7: (4.19442, 4.107079e-03, 8.473168e-04, -3.69577e-04, -8.118599e-05, 0.0, 0.0),
    8: (-48.78171, -1.593733e-03, -8.583683e-04, 1.140457e-04, -6.095099e-05, 0.0, 0.0),
    9: (2.437829, -2.399365e-02, 1.512214e-03, 2.334632e-04, -4.269855e-05, 0.0, 0.0),
    10: (-4.851063, -2.030353e-02, -1.180703e-03, 7.928203e-05, 4.69609e-06, -1.521401e-06, -1.92662e-07),
    11: (-9.407283, 4.673111e-03, -4.890927e-04, -5.233743e-05, -3.6365e-06, 1.194311e-07, 9.812453e-08),
    12: (0.2671189, 8.915345e-04, 4.430363e-04, -4.885985e-06, -1.037807e-06, -2.60696e-09, -5.74474e-09),
    13: (-5.024131, -7.749425e-03, 3.203477e-04, 5.861416e-06, -1.875554e-06, -2.20388e-08, 2.00387e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

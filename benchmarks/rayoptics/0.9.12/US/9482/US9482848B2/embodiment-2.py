"""US9482848B2/embodiment-2: miniature camera lens, 5 elements, 3.689 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 3.689 / 1.6
HALF_FIELD = 38.0001

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.422001, None),  # 1: stop
    (1.59557, 0.69227, (1.565, 58)),
    (4.89445, 0.491322, None),
    (-8.37883, 0.280336, (1.65, 21.4)),
    (7.50723, 0.115267, None),  # 5
    (5.86572, 0.243155, (1.65, 21.4)),
    (-10.2322, 0.486221, None),
    (-3.57116, 0.600001, (1.55, 56.5)),
    (-1.09535, 0.413136, None),
    (-2.54363, 0.272301, (1.583, 30.2)),  # 10
    (1.93921, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.255987, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.818324, 2.66648e-02, 1.43293e-02, -1.86114e-03, 1.97133e-03, 1.88212e-03, -3.64895e-04),
    3: (-4.616884, 1.65365e-02, -2.08481e-02, 2.46962e-02, -1.1472e-02, -1.59091e-03, 2.10363e-04),
    4: (30.144757, -8.55049e-02, 7.065e-03, 8.91561e-03, -2.02493e-02, 1.33056e-02, -1.35714e-07),
    5: (45.903041, -1.27717e-01, 2.4895e-02, -1.12566e-03, -2.12761e-02, 2.22076e-03, 1.74495e-07),
    6: (-24.21018, -7.18159e-02, -2.29571e-02, -1.91164e-02, 2.14696e-04, 6.62491e-03, -1.00644e-02),
    7: (50.0, -2.87474e-02, -2.04934e-02, -3.6297e-04, 1.47962e-03, 1.63463e-03, 3.79948e-03),
    8: (1.732841, -2.81598e-02, 8.73133e-03, 8.51534e-04, 1.0503e-03, 1.79875e-04, -5.22282e-04),
    9: (-3.200884, -1.52501e-02, 5.33878e-03, 1.26464e-03, -2.40693e-04, -1.55889e-04, -8.13786e-06),
    10: (-18.201546, -1.37126e-02, -5.349e-03, -1.89897e-04, 2.50006e-04, 2.91876e-05, -6.73092e-06),
    11: (-16.991944, -2.45628e-02, 1.8224e-03, -4.11755e-04, -3.282e-05, -1.67678e-06, 2.60464e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

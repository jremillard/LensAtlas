"""US7199940B2/example-5: zoom lens, 15 elements, 7.3 to 48.7 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d19, d24, d26, d30
    1: (7.3, 2.9, 2.2068, 21.2565, 4.4227, 5.4752, 4.5105, 0.999637),
    2: (24.0, 4.0, 19.9136, 6.7047, 2.0462, 16.2164, 6.763, 0.999389),
    3: (48.7, 5.0, 28.5702, 2.4, 1.699, 27.1884, 5.5814, 0.999051),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.17, -1.1807e-05, -2.8221e-07, 9.6728e-10, -3.6526e-11),
    20: (0.0, -1.605e-04, -4.498e-07, 1.2616e-08, -3.1336e-10),
}  # fmt: skip


def rows(d5, d12, d19, d24, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.7733, 1.2, (1.84666, 23.78)),  # 1
        (44.6048, 6.0, (1.62041, 60.29)),
        (502.6841, 0.1, None),
        (39.2284, 4.55, (1.497, 81.61)),
        (179.0209, d5, None),  # 5
        (231.9477, 2.25, (1.79668, 45.37)),
        (8.1352, 6.4, None),
        (-24.3449, 0.9, (1.62041, 60.29)),
        (19.8092, 0.1, None),
        (16.7821, 3.4, (1.84666, 23.78)),  # 10
        (-112.6407, 0.9, (1.6779, 55.34)),
        (129.3558, d12, None),
        (45.0022, 0.9, (1.801, 34.96)),
        (22.0792, 2.5, (1.49782, 82.52)),
        (-27.9147, 1.2, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (11.635, 3.7, (1.60738, 56.82)),
        (-11.2356, 1.6, (1.717, 47.93)),
        (19.118, d19, None),
        (42.2272, 3.5, (1.6779, 54.89)),  # 20
        (-13.6179, 0.1, None),
        (104.8201, 2.6, (1.48749, 70.24)),
        (-18.201, 1.0, (1.801, 34.96)),
        (23.5017, d24, None),
        (16.0661, 2.5, (1.48749, 70.24)),  # 25
        (53.8612, d26, None),
        (0.0, 1.72, (1.5168, 64.2)),
        (0.0, 1.441, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

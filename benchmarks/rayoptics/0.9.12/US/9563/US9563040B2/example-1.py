"""Endoscope objective, 7 elements, 0.569 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.03  # no value depends on it
DISTANCE = 4.878144  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.181585, -0.17099, 0.0292551, 0.0350339),
    6: (-0.484012, 0.0356447, 0.0300682, -0.0261528, 0.00609574),
    16: (0.0, 0.0413814, 0.00353986, 0.0553823, -0.0364465),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.286885, 1.883),  # 1
    (0.82194, 0.483607, None),
    (0.0, 0.475288, 1.9591),
    (-2.70744, 0.081967, None),
    (-7.77656, 0.803279, 1.5163),  # 5
    (1.5336, 0.327869, None),
    (0.0, 0.491803, 1.816),
    (0.0, 0.02459, None),
    (0.0, 0.0, None),
    (12.29508, 0.948401, 1.816),  # 10
    (-4.56082, 0.081967, None),
    (2.62295, 1.270492, 1.7292),
    (-1.77686, 0.327869, 1.9591),
    (-4.72357, 0.183674, None),
    (4.2934, 1.02459, 1.8061),  # 15
    (-4.64897, 0.491803, None),
    (0.0, 0.737705, 1.5163),
    (0.0, 0.57377, 1.5163),
    (0.0, 0.0, None),  # 19
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

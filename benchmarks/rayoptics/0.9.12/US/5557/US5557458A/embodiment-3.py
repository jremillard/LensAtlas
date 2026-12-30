"""Viewfinder with an eyepiece that tilts, relay lens, 0.5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00021177, -9.1324e-06, 1.1571e-06),
    8: (0.0, -1.5051e-05, 6.6766e-07, -2.0397e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.7852, 2.0, 1.49241),  # 1
    (-8.7808, 9.5644, None),
    (7.9924, 4.3255, 1.49241),
    (31.4555, 52.0044, None),
    (38.8011, 4.118, 1.7859),  # 5
    (-10.8596, 1.7011, 1.84666),
    (-35.6745, 0.9906, None),
    (0.0, 38.9986, 1.49241),
    (0.0, 39.4997, None),
    (-50.1465, 2.9904, 1.49241),  # 10
    (-13.6757, 10.7207, None),
    (17.0007, 4.4546, 1.49241),
    (86.0564, 19.3593, None),  # 13
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["front"] = focal_length(build(ROWS[4:9], first=5))
print(json.dumps(out))

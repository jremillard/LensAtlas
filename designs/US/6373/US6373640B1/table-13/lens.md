# Zoom lens of a digital camera with a field lens and a cover plate, f = 6.73 to 18 mm

- lens: US6373640B1/table-13
- source: US6373640B1
- example: Table 13, FIG. 13
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7323 to 18.025
- f_number: 3.5433 to 5.0069
- half_field_deg: 11.5 to 29.3423
- wavelength_um: 0.5461
- reading: AI

## Description

The camera lens of the switchable system: it can serve the sensor or the viewfinder. Two moving
groups, the first negative and the second positive, change the focal length. A weak lens in front of
the sensor straightens the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 546.1 nm, the first of the three wavelengths. V is formed with the two others,
  480 and 643.8 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.7323 | 3.5433 | 29.3423 | 13.6456 | 15.0257 | 1.036 |
| 2 | 11.6993 | 4.1783 | 17 | 4.4686 | 20.5176 | 1.1311 |
| 3 | 18.025 | 5.0069 | 11.5 | 0.122 | 27.6764 | 1.0701 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0797 | 0.9 | 1.622861 / 60.09 | SK16 |
| 2 | 5.281015 | 1.8 | air |  |
| 3 | 15.070017 | 2.3 | 1.590088 / 30.09 | CARBO, asphere |
| 4 | -43.686384 | 0.9 | air | asphere |
| 5 | -9.701923 | 0.9 | 1.489140 / 70.26 | Hoya FC5 |
| 6 | -138.786507 | d6 | air |  |
| 7 | infinity | 0.811253 | air | aperture stop |
| 8 | 8.584438 | 1.696788 | 1.518721 / 63.98 | BK7 |
| 9 | 176.4456 | 2.8056 | air |  |
| 10 | -9.582165 | 0.8 | 1.704439 / 29.82 | Hoya E-FD15 |
| 11 | 17.478984 | 0.30765 | air |  |
| 12 | 7.684152 | 2.4 | 1.492067 / 57.47 | ACRYL, asphere |
| 13 | -6.297309 | d13 | air | asphere |
| 14 | 47.852306 | 1 | 1.590088 / 30.09 | CARBO, asphere |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 0.55 | 1.524582 / 59.24 | K5 |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.41E-04 | -2.7449E-06 | 1.4345E-07 | 1.468E-08 |
| 4 | 0 | -3.59E-04 | -1.5485E-05 | 8.8996E-07 | -2.6341E-08 |
| 12 | 0 | -7.39E-04 | -9.4986E-05 | 9.3341E-06 | -1.4616E-07 |
| 13 | 0 | 5.76E-04 | -7.4944E-06 | -2.5618E-06 | 3.4164E-07 |
| 14 | 0 | -3.952E-03 | 5.26E-04 | -3.4852E-05 | 8.4331E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7323 | mm | 0.0269 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 11.6993 | mm | 0.0468 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 18.025 | mm | 0.0721 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 1.036 | mm | 0.00414 | printed | table |
| bf_2 | back focal length | position 2 | 1.1311 | mm | 0.00452 | printed | table |
| bf_3 | back focal length | position 3 | 1.0701 | mm | 0.00428 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
